from fastapi import FastAPI, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional, List
import os

from models import ChildProfile, MeltdownContext, ChatbotResponse
from chatbot import AutismCareCompanion
from storage import ProfileStore, ConversationStore

# Initialize FastAPI app
app = FastAPI(
    title="Autism Care Companion API",
    description="Real-time meltdown support for parents of autistic children",
    version="1.0.0"
)

# Enable CORS for website integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Update with your website domain in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global chatbot instance
chatbot = None

def get_chatbot(api_key: str, backup_keys: Optional[List[str]] = None):
    """Initialize chatbot with API key and optional backup keys"""
    global chatbot
    if chatbot is None:
        backup_list = []
        if backup_keys:
            backup_list = [k.strip() for k in backup_keys if k.strip()]
        chatbot = AutismCareCompanion(api_key=api_key, backup_keys=backup_list)
    return chatbot


# ============= PROFILE ENDPOINTS =============

@app.post("/api/profiles", tags=["Profiles"])
def create_profile(
    name: str,
    child_id: Optional[str] = None,
    age: Optional[int] = None,
    triggers: Optional[list] = None,
    successful_methods: Optional[list] = None,
    failed_methods: Optional[list] = None,
    notes: Optional[str] = None,
    preferred_communication: Optional[str] = None
):
    """Create or update a child profile"""
    try:
        profile = ProfileStore.create_or_update_profile(
            child_id=child_id,
            name=name,
            age=age,
            triggers=triggers or [],
            successful_methods=successful_methods or [],
            failed_methods=failed_methods or [],
            notes=notes,
            preferred_communication=preferred_communication
        )
        return {
            "status": "success",
            "child_id": profile.child_id,
            "message": f"Profile created for {profile.name}"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/api/profiles/{child_id}", tags=["Profiles"])
def get_profile(child_id: str):
    """Retrieve a child's profile"""
    profile = ProfileStore.get_profile(child_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    return profile.dict()


@app.put("/api/profiles/{child_id}", tags=["Profiles"])
def update_profile(
    child_id: str,
    name: Optional[str] = None,
    age: Optional[int] = None,
    triggers: Optional[list] = None,
    successful_methods: Optional[list] = None,
    failed_methods: Optional[list] = None,
    notes: Optional[str] = None,
    preferred_communication: Optional[str] = None
):
    """Update an existing profile"""
    try:
        profile = ProfileStore.get_profile(child_id)
        if not profile:
            raise HTTPException(status_code=404, detail="Profile not found")
        
        # Update only provided fields
        if name:
            profile.name = name
        if age:
            profile.age = age
        if triggers is not None:
            profile.triggers = triggers
        if successful_methods is not None:
            profile.successful_methods = successful_methods
        if failed_methods is not None:
            profile.failed_methods = failed_methods
        if notes:
            profile.notes = notes
        if preferred_communication:
            profile.preferred_communication = preferred_communication
        
        ProfileStore.save_profile(profile)
        
        return {
            "status": "success",
            "message": "Profile updated"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/api/profiles", tags=["Profiles"])
def list_profiles():
    """List all stored child profiles"""
    child_ids = ProfileStore.list_child_ids()
    profiles = [ProfileStore.get_profile(cid).dict() for cid in child_ids]
    return {
        "total": len(profiles),
        "profiles": profiles
    }


# ============= CHATBOT ENDPOINTS =============

@app.post("/api/meltdown-support", tags=["Chatbot"])
def get_meltdown_support(
    child_id: str,
    message: str,
    api_key: str = Header(None),
    backup_api_keys: Optional[str] = Header(None),
    detected_trigger: Optional[str] = None,
    recent_events: Optional[str] = None
):
    """
    Main endpoint: Get support for handling a meltdown
    
    Required headers:
    - api_key: Your primary Anthropic API key
    
    Optional headers:
    - backup_api_keys: Comma-separated backup API keys (e.g., "sk-ant-key2,sk-ant-key3")
    """
    if not api_key:
        raise HTTPException(status_code=401, detail="API key required in header")
    
    try:
        # Parse backup keys
        backup_list = None
        if backup_api_keys:
            backup_list = [k.strip() for k in backup_api_keys.split(",") if k.strip()]
        
        companion = get_chatbot(api_key, backup_list)
        result = companion.handle_meltdown(
            child_id=child_id,
            parent_message=message,
            detected_trigger=detected_trigger
        )
        
        if "error" in result:
            raise HTTPException(status_code=400, detail=result.get("message"))
        
        return result
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/chat", tags=["Chatbot"])
def chat_message(
    child_id: str,
    message: str,
    api_key: str = Header(None),
    backup_api_keys: Optional[str] = Header(None)
):
    """
    Low-level chat endpoint for conversational exchanges
    
    Required headers:
    - api_key: Your primary Anthropic API key
    
    Optional headers:
    - backup_api_keys: Comma-separated backup API keys
    """
    if not api_key:
        raise HTTPException(status_code=401, detail="API key required in header")
    
    try:
        # Parse backup keys
        backup_list = None
        if backup_api_keys:
            backup_list = [k.strip() for k in backup_api_keys.split(",") if k.strip()]
        
        companion = get_chatbot(api_key, backup_list)
        response = companion.get_chat_response(
            child_id=child_id,
            parent_message=message
        )
        
        return {
            "status": "success",
            "response": response
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============= HISTORY ENDPOINTS =============

@app.get("/api/history/{child_id}", tags=["History"])
def get_conversation_history(
    child_id: str,
    limit: int = 20
):
    """Retrieve conversation history for a child"""
    history = ConversationStore.get_conversation_history(child_id, limit=limit)
    return {
        "child_id": child_id,
        "message_count": len(history),
        "messages": history
    }


@app.delete("/api/history/{child_id}", tags=["History"])
def clear_conversation_history(child_id: str):
    """Clear conversation history for a child"""
    try:
        import os
        filepath = f"data/history/{child_id}_history.json"
        if os.path.exists(filepath):
            os.remove(filepath)
        
        return {
            "status": "success",
            "message": "History cleared"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# ============= HEALTH ENDPOINTS =============

@app.get("/health", tags=["System"])
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Autism Care Companion API"}


@app.get("/api/config", tags=["System"])
def get_config():
    """Get API configuration"""
    return {
        "service": "Autism Care Companion",
        "version": "1.0.0",
        "endpoints": {
            "profiles": "/api/profiles",
            "meltdown_support": "/api/meltdown-support",
            "chat": "/api/chat",
            "history": "/api/history"
        }
    }


# Root endpoint
@app.get("/")
def root():
    """API documentation link"""
    return {
        "message": "Autism Care Companion API",
        "docs": "/docs",
        "health": "/health"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
