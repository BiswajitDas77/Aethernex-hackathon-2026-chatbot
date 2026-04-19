# Quick Start Guide

Get your Autism Care Companion chatbot running in 5 minutes.

## Step 1: Get Your API Key

1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Sign up or log in
3. Go to **API Keys** section
4. Create a new API key
5. Copy it (keep it safe!)

## Step 2: Set Up the Project

### Option A: Local Development

```bash
# Clone/download the project
cd "Aethernex hackathon 2026 bot"

# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
echo ANTHROPIC_API_KEY=sk-ant-your-key-here > .env
# Then edit .env and paste your real API key
```

### Option B: Docker

```bash
# Build image
docker build -t autism-care-companion .

# Run container
docker run -e ANTHROPIC_API_KEY=sk-ant-your-key -p 8000:8000 autism-care-companion
```

## Step 3: Start the Server

```bash
python main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

## Step 4: Test It Out

### Option 1: Use the Web Interface

1. Open [index.html](index.html) in your browser
2. Go to **Settings** tab
3. Paste your API key
4. Make sure API URL is `http://localhost:8000`
5. Click **Test Connection**

### Option 2: Try the API Directly

Open your browser or use curl:

```bash
# Test health check
curl http://localhost:8000/health

# View interactive docs
http://localhost:8000/docs
```

### Option 3: Run Python Examples

```bash
# Make sure server is running in another terminal
python examples.py
```

## Step 5: Create a Child Profile

The chatbot needs to know about the child. Go to the **Child Profile** tab in the web interface:

- **Name**: Emma
- **Age**: 5
- **Triggers**: loud noises, sudden changes, crowded places
- **Methods that work**: breathing exercises, quiet space, weighted blanket
- **Methods to avoid**: time-outs, forced eye contact
- **Notes**: Responds well to visual communication

Click **Save Profile**.

## Step 6: Get Support

Go to **Get Support** tab:

1. Select the child from the dropdown
2. Type what's happening: `"She's screaming and won't stop. I'm not sure what triggered it."`
3. Click **Get Guidance**

You'll get a warm, practical response!

## Deploying to Production

### AWS Lambda

```bash
# Install serverless
npm install -g serverless

# Deploy
serverless deploy --param="apiKey=sk-ant-your-key"
```

### Google Cloud Functions

```bash
gcloud functions deploy autism-care-companion \
  --runtime python311 \
  --trigger-http \
  --set-env-vars ANTHROPIC_API_KEY=sk-ant-your-key \
  --entry-point app
```

### Your Own Website

Embed the chatbot on your website by including `index.html` or using the API:

```html
<iframe src="https://your-api.com/chatbot"></iframe>
```

Or call the API from your frontend:

```javascript
const response = await fetch('https://your-api.com/api/meltdown-support', {
  method: 'POST',
  headers: { 'api_key': 'sk-ant-your-key' },
  body: JSON.stringify({
    child_id: 'emma-123',
    message: 'She\'s crying and won\'t stop'
  })
});
```

## Troubleshooting

### "API key required"
Make sure you're passing the API key in the request header:
```
Headers: { "api_key": "sk-ant-your-key" }
```

### "Profile not found"
Create a child profile first in the web interface or via the API.

### Server won't start
Check that port 8000 is free:
```bash
# Windows
netstat -ano | findstr :8000

# Mac/Linux
lsof -i :8000
```

### Connection refused
Make sure the server is running (`python main.py` in another terminal).

## API Quick Reference

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/profiles` | POST | Create child profile |
| `/api/profiles/{child_id}` | GET | Get profile |
| `/api/meltdown-support` | POST | Get guidance |
| `/api/chat` | POST | Continue conversation |
| `/api/history/{child_id}` | GET | View history |
| `/health` | GET | Check if server is running |

## Next Steps

1. ✅ Set up and run locally
2. ✅ Test with sample data
3. ✅ Integrate with your website
4. ✅ Deploy to production
5. ✅ Add more child profiles
6. ✅ Gather feedback from parents

## Need Help?

- Read [README.md](README.md) for detailed documentation
- Check [examples.py](examples.py) for code samples
- Review the interactive API docs: `http://localhost:8000/docs`

---

**Remember:** Always encourage parents to reach out to professionals when needed. This is a support tool, not a replacement for therapy.
