# Project Setup Complete! 🎉

Your **Autism Care Companion Chatbot** is ready to go.

## 📁 Project Structure

```
Aethernex hackathon 2026 bot/
├── main.py                 # FastAPI application (main entry point)
├── models.py              # Data models and schemas
├── storage.py             # JSON-based data storage
├── chatbot.py             # Core chatbot logic with Claude
├── index.html             # Web interface for parents
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variable template
├── .gitignore            # Git ignore rules
│
├── 📚 Documentation:
├── README.md              # Full documentation
├── QUICKSTART.md          # 5-minute setup guide
├── INTEGRATION.md         # How to embed on your website
│
├── 🚀 Deployment:
├── sqlite_helper.py       # Database helper (optional)
├── serverless.yml         # AWS Lambda config
├── Dockerfile            # Container image
├── docker-compose.yml    # Local Docker setup
│
├── 💾 Data (auto-created):
├── data/
│   ├── profiles/         # Child profiles (JSON files)
│   └── history/          # Conversation history (JSON files)
│
└── 🧪 Testing:
    └── examples.py        # Usage examples and API tests
```

## 🚀 Quick Start

### 1️⃣ Get API Key
- Visit [console.anthropic.com](https://console.anthropic.com)
- Create an account
- Generate an API key

### 2️⃣ Install & Run

**Option A: Local Python**
```bash
pip install -r requirements.txt
python main.py
```

**Option B: Docker**
```bash
docker build -t care-companion .
docker run -e ANTHROPIC_API_KEY=sk-ant-your-key -p 8000:8000 care-companion
```

### 3️⃣ Open Web Interface
- Browser: `http://localhost:8000/docs` (API docs)
- Or open `index.html` directly

### 4️⃣ Create Child Profile
Add a profile with:
- Child's name & age
- Known triggers
- Methods that work
- Methods to avoid

### 5️⃣ Get Support
Describe what's happening → Get warm, practical guidance

## 📋 File Descriptions

### Core Files

| File | Purpose |
|------|---------|
| `main.py` | FastAPI app with all endpoints |
| `chatbot.py` | Claude integration & response logic |
| `models.py` | Pydantic data structures |
| `storage.py` | JSON file storage management |

### Frontend

| File | Purpose |
|------|---------|
| `index.html` | Full web interface with UI |

### Documentation

| File | Best For |
|------|----------|
| `README.md` | Complete reference |
| `QUICKSTART.md` | First-time setup |
| `INTEGRATION.md` | Website embedding |

### Deployment

| File | Use Case |
|------|----------|
| `Dockerfile` | Container deployment |
| `serverless.yml` | AWS Lambda |
| `docker-compose.yml` | Local development with Docker |

### Testing

| File | Purpose |
|------|---------|
| `examples.py` | API usage examples |

## 🔑 API Endpoints Overview

### Profile Management
```
POST   /api/profiles              → Create a profile
GET    /api/profiles              → List all profiles
GET    /api/profiles/{id}         → Get specific profile
PUT    /api/profiles/{id}         → Update profile
```

### Chat & Support
```
POST   /api/meltdown-support      → Get real-time guidance (main endpoint)
POST   /api/chat                  → General chat/follow-up
```

### History
```
GET    /api/history/{id}          → Get conversation history
DELETE /api/history/{id}          → Clear conversation history
```

### System
```
GET    /health                    → Health check
GET    /api/config                → Get API info
GET    /                          → API info
```

## 🎯 Core Features

✅ **Personalized Support** - Each child has unique triggers & successful methods  
✅ **Real-Time Guidance** - 1-2 simple steps at a time  
✅ **Safety-First** - Escalates to professionals when needed  
✅ **Warm Tone** - Supportive, never clinical  
✅ **Conversation Memory** - Tracks past interactions  
✅ **Easy Integration** - RESTful API, works with any website  

## 🛠️ Tech Stack

- **Backend**: Python + FastAPI
- **LLM**: Anthropic Claude
- **Storage**: JSON files (easily upgradeable to database)
- **Frontend**: Vanilla JavaScript + HTML/CSS
- **Deployment**: Docker, Serverless (AWS Lambda, Google Cloud), Traditional servers

## 📦 Dependencies

See `requirements.txt`:
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `anthropic` - Claude API client
- `pydantic` - Data validation

## 🌐 Integration Options

1. **Web Interface** - Use `index.html` directly
2. **Embed on Website** - iframe or custom widget
3. **React Component** - NPM ready
4. **Vue Component** - Ready to go
5. **WordPress** - Shortcode plugin
6. **API Only** - Build your own UI

See `INTEGRATION.md` for detailed examples.

## 🚀 Deployment Options

| Platform | Time | Cost | Difficulty |
|----------|------|------|------------|
| Local | 5 min | $0 | Easy |
| Docker | 10 min | $0-5 | Easy |
| Railway | 15 min | $5-10 | Easy |
| AWS Lambda | 30 min | $0.20/M | Medium |
| Google Cloud | 30 min | $0.40/M | Medium |
| Your VPS | 30 min | $5-20 | Medium |

## 📚 Next Steps

1. ✅ Read `QUICKSTART.md` for 5-minute setup
2. ✅ Open `index.html` and test locally
3. ✅ Create sample child profiles
4. ✅ Try the support chat
5. ✅ Read `INTEGRATION.md` for website embedding
6. ✅ Deploy to production using Docker or serverless

## ❓ FAQ

**Q: Can I use a different LLM?**  
A: Yes! Modify `chatbot.py` to use OpenAI, Google Gemini, or other providers.

**Q: How do I store data in a real database?**  
A: Update `storage.py` to use PostgreSQL, MongoDB, Firebase, etc.

**Q: Can parents manage multiple children?**  
A: Yes! Each child has a unique profile ID. Use the UI to switch between them.

**Q: Is this HIPAA compliant?**  
A: Not by default. For health data, add encryption and use HIPAA-compliant hosting.

**Q: Can I customize the tone/behavior?**  
A: Yes! Edit the system prompt in `chatbot.py`'s `build_system_prompt()` method.

## 🔐 Security Checklist

- [ ] Keep `ANTHROPIC_API_KEY` in environment variables only
- [ ] Use HTTPS in production
- [ ] Add authentication if storing parent data
- [ ] Encrypt sensitive data
- [ ] Use backend proxy to hide API key
- [ ] Set CORS to your domain only
- [ ] Regular security updates of dependencies

## 📞 Support

For questions:
1. Check the documentation files
2. Review `examples.py` for API usage
3. Check `index.html` for UI implementation
4. Read FastAPI docs at `http://localhost:8000/docs`

## 🎓 Learning Resources

- FastAPI: https://fastapi.tiangolo.com
- Claude API: https://docs.anthropic.com
- Docker: https://docs.docker.com/get-started
- AWS Lambda: https://docs.aws.amazon.com/lambda

## 📝 License

This is a specialized care tool meant to support parents. Use responsibly and always encourage professional consultation when needed.

---

## What's Included

✅ Full working chatbot system  
✅ Web interface for parents  
✅ REST API for integration  
✅ Docker & serverless configs  
✅ Complete documentation  
✅ Code examples  
✅ Security best practices  

## What's NOT Included

❌ Autistic child diagnosis or treatment  
❌ Professional therapy replacement  
❌ Real-time video/phone support  
❌ Medical advice  
❌ Emergency services connection  

**Always encourage parents to seek professional help when needed.**

---

**Ready to go!** Start with `QUICKSTART.md` → then `INTEGRATION.md` → then deploy! 🚀
