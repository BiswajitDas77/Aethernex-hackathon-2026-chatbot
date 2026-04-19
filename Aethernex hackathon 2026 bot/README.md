# Autism Care Companion API

A real-time chatbot API that helps parents handle meltdowns in autistic children with calm, personalized guidance.

## Features

✅ **Personalized Support** - Remembers each child's triggers, successful methods, and what to avoid  
✅ **Real-time Meltdown Guidance** - 1-2 simple, actionable steps tailored to the moment  
✅ **Warm, Non-Clinical Tone** - Sounds like a supportive expert, not a robot  
✅ **Safety-First** - Escalates to professionals when needed  
✅ **Conversation History** - Tracks interactions for continuity  
✅ **Easy Integration** - RESTful API, works with any website  

## Quick Start

### 1. Setup

```bash
# Clone/download the repository
cd "Aethernex hackathon 2026 bot"

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure API Key

Create a `.env` file:
```
ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
```

Or pass the API key in the request header (recommended for production).

### 3. Run Locally

```bash
python main.py
```

Server runs at `http://localhost:8000`  
Auto-generated docs: `http://localhost:8000/docs`

## API Endpoints

### Create/Manage Child Profiles

**POST** `/api/profiles`
```json
{
  "name": "Emma",
  "age": 5,
  "triggers": ["loud noises", "sudden changes", "crowded places"],
  "successful_methods": ["quiet breathing exercises", "weighted blanket", "visual schedules"],
  "failed_methods": ["time-outs", "forced eye contact"],
  "notes": "Responds better to visual cues",
  "preferred_communication": "visual"
}
```

**GET** `/api/profiles/{child_id}` - Retrieve a profile  
**PUT** `/api/profiles/{child_id}` - Update a profile  
**GET** `/api/profiles` - List all profiles  

### Get Meltdown Support (Main Endpoint)

**POST** `/api/meltdown-support`

```json
{
  "child_id": "abc123",
  "message": "She's screaming and won't stop. She hit me twice.",
  "detected_trigger": "noise from the TV",
  "recent_events": "Had a stressful morning at school"
}
```

**Headers:**
```
api_key: sk-ant-your-key
```

**Response:**
```json
{
  "action": "SUGGEST",
  "response": "It sounds like the loud noise overwhelmed her.\n\nTurn off the TV and sit with her in a quiet space.\nGuide slow breathing together—she's done this before and it works.",
  "child_name": "Emma",
  "risk_level": "medium",
  "status": "success"
}
```

### General Chat

**POST** `/api/chat`

```json
{
  "child_id": "abc123",
  "message": "What should I do next?"
}
```

### Conversation History

**GET** `/api/history/{child_id}?limit=20` - Get recent messages  
**DELETE** `/api/history/{child_id}` - Clear history  

---

## Integration Example

### JavaScript/Web Integration

```javascript
async function getMeltdownSupport(childId, parentMessage) {
  const response = await fetch('http://your-api-url/api/meltdown-support', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'api_key': 'sk-ant-your-key'
    },
    body: JSON.stringify({
      child_id: childId,
      message: parentMessage,
      detected_trigger: null
    })
  });
  
  const data = await response.json();
  return data.response;
}
```

### Python Integration

```python
import requests

def get_support(child_id, message):
    url = "http://localhost:8000/api/meltdown-support"
    headers = {"api_key": "sk-ant-your-key"}
    payload = {
        "child_id": child_id,
        "message": message
    }
    
    response = requests.post(url, json=payload, headers=headers)
    return response.json()['response']
```

---

## Deployment

### AWS Lambda

1. Install serverless framework: `npm install -g serverless`
2. Create `serverless.yml`:

```yaml
service: autism-care-companion

provider:
  name: aws
  runtime: python3.11
  environment:
    ANTHROPIC_API_KEY: ${env:ANTHROPIC_API_KEY}

functions:
  api:
    handler: main.handler
    events:
      - http:
          path: /{proxy+}
          method: ANY
          cors: true
```

3. Deploy: `serverless deploy`

### Google Cloud Functions

1. Create `main.py` with FastAPI app
2. Create `requirements.txt`
3. Deploy:

```bash
gcloud functions deploy autism-care-companion \
  --runtime python311 \
  --trigger-http \
  --set-env-vars ANTHROPIC_API_KEY=your-key \
  --entry-point app
```

### Docker Deployment

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Run:
```bash
docker build -t autism-care-companion .
docker run -e ANTHROPIC_API_KEY=your-key -p 8000:8000 autism-care-companion
```

---

## Core Behaviors

The system follows these rules:

1. **Always calm and reassuring** - Never clinical or judgmental
2. **1-2 steps max** - Parent is stressed, keep it simple
3. **Short sentences** - Clear and easy to understand
4. **Personalized** - Uses child's history and proven methods
5. **Safety first** - Escalates for self-harm or aggressive behavior
6. **Supportive tone** - Like an expert sitting beside the parent
7. **Never says "I'm an AI"** - Presents as a helpful companion

---

## Data Storage

Profiles and conversation history are stored as JSON in `/data/` directory:

```
data/
├── profiles/          # Child profiles (one file per child)
│   └── abc123.json
└── history/           # Conversation history
    └── abc123_history.json
```

For production, consider migrating to a database (PostgreSQL, MongoDB, Firestore).

---

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `ANTHROPIC_API_KEY` | Yes | Your Claude API key from [console.anthropic.com](https://console.anthropic.com) |

---

## FAQ

**Q: How do I get an Anthropic API key?**  
A: Sign up at [console.anthropic.com](https://console.anthropic.com) and create an API key in settings.

**Q: Can I use a different LLM?**  
A: Yes. Modify `chatbot.py` to use OpenAI, Google Gemini, or another provider.

**Q: How is data stored?**  
A: Locally as JSON files by default. Production deployments should use a database.

**Q: Can parents update their child's profile?**  
A: Yes, via the PUT endpoint. You can add a UI for this on your website.

**Q: What if the API key is compromised?**  
A: Rotate your key immediately in the Anthropic console.

---

## License

This is a specialized care tool. Use responsibly and always encourage professional consultation when needed.

---

## Support

For issues, questions, or contributions, please open an issue or contact support.

**Remember:** This tool supplements professional care, not replaces it.
