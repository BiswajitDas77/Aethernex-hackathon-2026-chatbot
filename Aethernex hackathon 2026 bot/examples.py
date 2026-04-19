"""
Example: How to use the Autism Care Companion API

Run this after:
1. Creating child profiles
2. Starting the server: python main.py
"""

import requests
import json

# Configuration
API_URL = "http://localhost:8000"
API_KEY = "sk-ant-your-key"  # Replace with your Anthropic API key

# ============= EXAMPLE 1: Create a Child Profile =============
def create_child_profile():
    """Create a profile for a child"""
    
    payload = {
        "name": "Emma",
        "age": 5,
        "triggers": ["loud noises", "sudden changes", "crowded places"],
        "successful_methods": ["quiet breathing exercises", "weighted blanket", "visual schedules"],
        "failed_methods": ["time-outs", "forced eye contact", "shouting"],
        "notes": "Responds well to visual communication",
        "preferred_communication": "visual"
    }
    
    response = requests.post(
        f"{API_URL}/api/profiles",
        json=payload
    )
    
    result = response.json()
    print(f"Created profile: {result}")
    return result.get("child_id")


# ============= EXAMPLE 2: Get Meltdown Support =============
def get_meltdown_support(child_id):
    """Get real-time guidance for a meltdown"""
    
    headers = {
        "api_key": API_KEY
    }
    
    payload = {
        "child_id": child_id,
        "message": "She's screaming and won't stop. She hit me twice. I'm not sure what set her off.",
        "detected_trigger": "sudden noise from the TV",
        "recent_events": "We had a stressful morning at school"
    }
    
    response = requests.post(
        f"{API_URL}/api/meltdown-support",
        json=payload,
        headers=headers
    )
    
    result = response.json()
    print("\n" + "="*60)
    print("MELTDOWN SUPPORT:")
    print("="*60)
    print(f"Action: {result.get('action')}")
    print(f"Child: {result.get('child_name')}")
    print(f"Risk Level: {result.get('risk_level')}")
    print(f"\nGuidance:\n{result.get('response')}")
    print("="*60)


# ============= EXAMPLE 3: Chat for Follow-up =============
def send_chat_message(child_id, message):
    """Send a follow-up question"""
    
    headers = {
        "api_key": API_KEY
    }
    
    payload = {
        "child_id": child_id,
        "message": message
    }
    
    response = requests.post(
        f"{API_URL}/api/chat",
        json=payload,
        headers=headers
    )
    
    result = response.json()
    print(f"\nResponse: {result.get('response')}")


# ============= EXAMPLE 4: Get Conversation History =============
def get_history(child_id):
    """Retrieve conversation history"""
    
    response = requests.get(
        f"{API_URL}/api/history/{child_id}?limit=10"
    )
    
    result = response.json()
    print(f"\nConversation history ({result.get('message_count')} messages):")
    for msg in result.get('messages', []):
        role = "Parent" if msg['role'] == 'parent' else "Companion"
        print(f"\n{role}:\n{msg['content']}")


# ============= EXAMPLE 5: Update Profile =============
def update_profile(child_id):
    """Update a child's profile with new information"""
    
    payload = {
        "triggers": ["loud noises", "sudden changes", "crowded places", "unexpected transitions"],
        "successful_methods": ["quiet breathing", "weighted blanket", "visual schedules", "fidget toys"]
    }
    
    response = requests.put(
        f"{API_URL}/api/profiles/{child_id}",
        json=payload
    )
    
    result = response.json()
    print(f"\nProfile updated: {result}")


# ============= EXAMPLE 6: Get All Profiles =============
def list_all_profiles():
    """List all stored child profiles"""
    
    response = requests.get(
        f"{API_URL}/api/profiles"
    )
    
    result = response.json()
    print(f"\nTotal profiles: {result.get('total')}")
    for profile in result.get('profiles', []):
        print(f"\n- {profile['name']} (ID: {profile['child_id']})")
        print(f"  Age: {profile.get('age', 'Unknown')}")
        print(f"  Triggers: {', '.join(profile['triggers'])}")
        print(f"  Comm. style: {profile.get('preferred_communication', 'Not specified')}")


# ============= EXAMPLE 7: Get Specific Profile =============
def get_profile(child_id):
    """Retrieve a specific child's profile"""
    
    response = requests.get(
        f"{API_URL}/api/profiles/{child_id}"
    )
    
    if response.status_code == 200:
        profile = response.json()
        print(f"\nChild Profile: {profile['name']}")
        print(f"  Age: {profile.get('age', 'Unknown')}")
        print(f"  Triggers: {json.dumps(profile['triggers'], indent=2)}")
        print(f"  Works well: {json.dumps(profile['successful_methods'], indent=2)}")
        print(f"  Avoid: {json.dumps(profile['failed_methods'], indent=2)}")
    else:
        print(f"Error: Profile not found")


# ============= MAIN EXECUTION =============
if __name__ == "__main__":
    print("Autism Care Companion - API Examples\n")
    
    # Check if server is running
    try:
        response = requests.get(f"{API_URL}/health")
        print(f"✓ Server is running\n")
    except:
        print("✗ Server not running. Start it with: python main.py")
        exit(1)
    
    # Run examples
    print("1. Creating a child profile...")
    child_id = create_child_profile()
    
    if child_id:
        print("\n2. Getting meltdown support...")
        get_meltdown_support(child_id)
        
        print("\n3. Sending follow-up question...")
        send_chat_message(child_id, "What if she doesn't respond to that?")
        
        print("\n4. Retrieving conversation history...")
        get_history(child_id)
        
        print("\n5. Updating the profile...")
        update_profile(child_id)
        
        print("\n6. Listing all profiles...")
        list_all_profiles()
        
        print("\n7. Getting specific profile...")
        get_profile(child_id)
