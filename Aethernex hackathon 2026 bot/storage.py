import json
import os
from pathlib import Path
from typing import Optional, List, Dict
from models import ChildProfile, ConversationMessage
import uuid
from datetime import datetime

# Storage paths
DATA_DIR = Path("data")
PROFILES_DIR = DATA_DIR / "profiles"
HISTORY_DIR = DATA_DIR / "history"

# Create directories if they don't exist
DATA_DIR.mkdir(exist_ok=True)
PROFILES_DIR.mkdir(exist_ok=True)
HISTORY_DIR.mkdir(exist_ok=True)


class ProfileStore:
    """Manages child profile storage and retrieval"""
    
    @staticmethod
    def save_profile(profile: ChildProfile) -> bool:
        """Save a child profile to JSON"""
        try:
            filepath = PROFILES_DIR / f"{profile.child_id}.json"
            with open(filepath, 'w') as f:
                json.dump(profile.dict(), f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving profile: {e}")
            return False
    
    @staticmethod
    def get_profile(child_id: str) -> Optional[ChildProfile]:
        """Retrieve a child profile"""
        try:
            filepath = PROFILES_DIR / f"{child_id}.json"
            if not filepath.exists():
                return None
            
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            return ChildProfile(**data)
        except Exception as e:
            print(f"Error retrieving profile: {e}")
            return None
    
    @staticmethod
    def list_child_ids() -> List[str]:
        """Get all stored child IDs"""
        try:
            files = list(PROFILES_DIR.glob("*.json"))
            return [f.stem for f in files]
        except Exception as e:
            print(f"Error listing profiles: {e}")
            return []
    
    @staticmethod
    def create_or_update_profile(**kwargs) -> ChildProfile:
        """Create or update a profile with flexible parameters"""
        profile = ChildProfile(
            child_id=kwargs.get('child_id', str(uuid.uuid4())),
            name=kwargs.get('name', 'Child'),
            triggers=kwargs.get('triggers', []),
            successful_methods=kwargs.get('successful_methods', []),
            failed_methods=kwargs.get('failed_methods', []),
            notes=kwargs.get('notes'),
            age=kwargs.get('age'),
            preferred_communication=kwargs.get('preferred_communication')
        )
        ProfileStore.save_profile(profile)
        return profile


class ConversationStore:
    """Manages conversation history"""
    
    @staticmethod
    def save_conversation(child_id: str, message: str, role: str):
        """Append a message to conversation history"""
        try:
            filepath = HISTORY_DIR / f"{child_id}_history.json"
            
            history = []
            if filepath.exists():
                with open(filepath, 'r') as f:
                    history = json.load(f)
            
            msg_entry = {
                "role": role,
                "content": message,
                "timestamp": datetime.now().isoformat()
            }
            history.append(msg_entry)
            
            with open(filepath, 'w') as f:
                json.dump(history, f, indent=2)
            
            return True
        except Exception as e:
            print(f"Error saving conversation: {e}")
            return False
    
    @staticmethod
    def get_conversation_history(child_id: str, limit: int = 10) -> List[Dict]:
        """Retrieve recent conversation history"""
        try:
            filepath = HISTORY_DIR / f"{child_id}_history.json"
            
            if not filepath.exists():
                return []
            
            with open(filepath, 'r') as f:
                history = json.load(f)
            
            # Return last 'limit' messages
            return history[-limit:]
        except Exception as e:
            print(f"Error retrieving history: {e}")
            return []
