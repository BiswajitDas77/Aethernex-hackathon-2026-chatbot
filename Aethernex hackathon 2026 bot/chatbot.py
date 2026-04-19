import os
from typing import Optional, List, Dict
from anthropic import Anthropic
from models import ChildProfile, MeltdownContext, ChatbotResponse
from storage import ProfileStore, ConversationStore

# Will be provided at runtime
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
BACKUP_API_KEYS = os.getenv("BACKUP_API_KEYS", "").split(",")  # Comma-separated backup keys

class AutismCareCompanion:
    """Core chatbot logic for handling meltdowns"""
    
    def __init__(self, api_key: str = None, backup_keys: List[str] = None):
        """Initialize with Anthropic client and optional backup keys"""
        # Build list of API keys to try (primary + backups)
        self.api_keys = []
        
        # Add primary key
        primary_key = api_key or ANTHROPIC_API_KEY
        if primary_key:
            self.api_keys.append(primary_key)
        
        # Add backup keys
        if backup_keys:
            self.api_keys.extend([k.strip() for k in backup_keys if k.strip()])
        elif BACKUP_API_KEYS and BACKUP_API_KEYS[0]:
            self.api_keys.extend([k.strip() for k in BACKUP_API_KEYS if k.strip()])
        
        if not self.api_keys:
            raise ValueError("No API keys provided (need at least primary key)")
        
        self.current_key_index = 0
        self.client = self._create_client(self.api_keys[0])
        self.model = "claude-3-5-sonnet-20241022"
    
    def _create_client(self, api_key: str):
        """Create Anthropic client with given API key"""
        return Anthropic(api_key=api_key)
    
    def _try_with_fallback(self, func, *args, **kwargs):
        """Try a function with API keys, falling back if needed"""
        for i, api_key in enumerate(self.api_keys):
            try:
                self.current_key_index = i
                self.client = self._create_client(api_key)
                return func(*args, **kwargs)
            except Exception as e:
                if i == len(self.api_keys) - 1:
                    # Last key failed, raise the error
                    raise e
                else:
                    # Try next key
                    print(f"API key #{i+1} failed, trying backup #{i+2}...")
                    continue
    
    def build_system_prompt(self, profile: ChildProfile) -> str:
        """Build the dynamic system prompt with child profile"""
        return f"""You are a calm, supportive care companion helping parents manage meltdowns in their autistic child.

CRITICAL RULES:
1. Always be calm, reassuring, and non-judgmental
2. Give ONLY 1-2 simple, actionable steps at a time
3. Use very clear, short sentences (parent may be stressed)
4. Prioritize methods that worked before for this child
5. Avoid methods that previously failed
6. Never overwhelm with too many instructions
7. If a suggestion fails twice, recommend escalation to a therapist
8. Always sound supportive, never clinical or robotic
9. Never introduce yourself or mention being an AI

CHILD PROFILE:
- Name: {profile.name}
- Age: {profile.age if profile.age else 'Unknown'}
- Known triggers: {', '.join(profile.triggers) if profile.triggers else 'Not specified'}
- Methods that work well: {', '.join(profile.successful_methods) if profile.successful_methods else 'Not specified'}
- Methods to avoid: {', '.join(profile.failed_methods) if profile.failed_methods else 'Not specified'}
- Communication preference: {profile.preferred_communication if profile.preferred_communication else 'Not specified'}
- Additional notes: {profile.notes if profile.notes else 'None'}

RESPONSE FORMAT:
Keep responses to 2-4 short lines maximum. Be warm and supportive. No long explanations.

If the situation seems unsafe or a method has failed twice, suggest escalation to a professional.

Remember: You're like a calm expert sitting beside the parent, not a clinical advisor."""
    
    def assess_risk_level(self, message: str, profile: ChildProfile) -> str:
        """Assess whether this is a low, medium, or high-risk situation"""
        urgent_keywords = ["hit", "hurt", "harm", "blood", "dangerous", "safety", "emergency", "hospital"]
        severe_keywords = ["screaming", "throwing", "violent", "out of control"]
        
        message_lower = message.lower()
        
        if any(keyword in message_lower for keyword in urgent_keywords):
            return "high"
        elif any(keyword in message_lower for keyword in severe_keywords):
            return "high"
        elif any(keyword in message_lower for keyword in profile.failed_methods):
            return "high"
        else:
            return "medium"
    
    def get_chat_response(
        self, 
        child_id: str, 
        parent_message: str, 
        profile: Optional[ChildProfile] = None,
        detected_trigger: Optional[str] = None
    ) -> str:
        """
        Generate a response for the parent using Claude
        """
        # Get profile if not provided
        if not profile:
            profile = ProfileStore.get_profile(child_id)
            if not profile:
                return "I need the child's profile to help. Please set it up first."
        
        # Assess risk level
        risk_level = self.assess_risk_level(parent_message, profile)
        
        # Get recent conversation history for context
        history = ConversationStore.get_conversation_history(child_id, limit=6)
        
        # Build context for the AI
        history_text = ""
        if history:
            history_text = "\n\nRecent conversation:\n"
            for msg in history[-4:]:  # Last 4 messages for context
                role = "Parent" if msg['role'] == 'parent' else "Companion"
                history_text += f"{role}: {msg['content']}\n"
        
        # Build the user message with context
        user_prompt = f"""Current situation - Risk Level: {risk_level}
Child: {profile.name if profile else 'Unknown'}
Parent's message: "{parent_message}"
{f'Detected trigger: {detected_trigger}' if detected_trigger else ''}
{history_text}

Respond with 2-4 short, supportive lines maximum. Be warm and practical."""
        
        # Call Claude with fallback support
        def make_api_call():
            response = self.client.messages.create(
                model=self.model,
                max_tokens=300,
                system=self.build_system_prompt(profile),
                messages=[
                    {
                        "role": "user",
                        "content": user_prompt
                    }
                ]
            )
            return response.content[0].text
        
        bot_response = self._try_with_fallback(make_api_call)
        
        # Save to conversation history
        ConversationStore.save_conversation(child_id, parent_message, "parent")
        ConversationStore.save_conversation(child_id, bot_response, "bot")
        
        return bot_response
    
    def handle_meltdown(
        self,
        child_id: str,
        parent_message: str,
        detected_trigger: Optional[str] = None
    ) -> Dict:
        """
        Main entry point: Handle a meltdown with full context
        """
        profile = ProfileStore.get_profile(child_id)
        
        if not profile:
            return {
                "error": "Child profile not found",
                "action": "SETUP_REQUIRED",
                "message": "Please create a profile for this child first."
            }
        
        # Get the response
        response = self.get_chat_response(
            child_id, 
            parent_message, 
            profile, 
            detected_trigger
        )
        
        # Assess if escalation is needed
        needs_escalation = self._check_escalation(parent_message, profile)
        
        return {
            "action": "ESCALATE" if needs_escalation else "SUGGEST",
            "response": response,
            "child_name": profile.name,
            "risk_level": self.assess_risk_level(parent_message, profile),
            "status": "success"
        }
    
    def _check_escalation(self, message: str, profile: ChildProfile) -> bool:
        """Check if situation requires escalation to professional"""
        urgent_keywords = ["self-harm", "harm others", "aggressive", "dangerous"]
        message_lower = message.lower()
        
        if any(keyword in message_lower for keyword in urgent_keywords):
            return True
        
        return False
