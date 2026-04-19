from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class ChildProfile(BaseModel):
    """Child's behavioral profile for personalization"""
    child_id: str
    name: str
    triggers: List[str]  # Things that typically cause meltdowns
    successful_methods: List[str]  # Methods that have worked
    failed_methods: List[str]  # Methods to avoid
    notes: Optional[str] = None
    age: Optional[int] = None
    preferred_communication: Optional[str] = None  # visual, verbal, tactile, etc.

class MeltdownContext(BaseModel):
    """Current situation context"""
    child_id: str
    parent_message: str
    time: Optional[str] = None
    day: Optional[str] = None
    risk_level: Optional[str] = "medium"  # low, medium, high
    detected_trigger: Optional[str] = None
    recent_events: Optional[str] = None  # Any recent stressors

class ChatbotResponse(BaseModel):
    """Response structure for the parent"""
    action: str  # SUGGEST or ESCALATE
    recommended_method: str
    reason: str
    instruction: str
    escalation_message: Optional[str] = None

class ConversationMessage(BaseModel):
    """Message structure for conversation history"""
    role: str  # "parent" or "bot"
    content: str
    timestamp: datetime
