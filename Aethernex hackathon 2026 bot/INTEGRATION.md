# Integration Guide

How to add the Autism Care Companion chatbot to your website.

## Option 1: Embed the Full Web Interface

Use this if you want the complete UI with profile management.

### HTML Embedding

```html
<iframe 
  src="https://your-api-domain.com/index.html"
  width="100%"
  height="800px"
  style="border: none; border-radius: 10px;"
></iframe>
```

### Configuration

Users will need to:
1. Paste their API key in Settings
2. Create child profiles
3. Use the chat interface

## Option 2: Minimal Chat Widget

Embed just the chat interface for your website.

### Simple Widget Code

```html
<!-- Add this to your website -->
<div id="care-companion-widget"></div>

<script>
  (function() {
    const widget = document.getElementById('care-companion-widget');
    widget.innerHTML = `
      <div style="position: fixed; bottom: 20px; right: 20px; width: 400px; max-height: 600px; 
                  background: white; border-radius: 12px; box-shadow: 0 5px 40px rgba(0,0,0,0.2);
                  z-index: 9999; display: flex; flex-direction: column;">
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;
                    padding: 20px; border-radius: 12px 12px 0 0; font-weight: bold;">
          💙 Care Companion
        </div>
        <div style="flex: 1; overflow-y: auto; padding: 20px; min-height: 400px;">
          <div id="chat-messages"></div>
        </div>
        <div style="padding: 15px; border-top: 1px solid #e0e0e0;">
          <input type="text" id="chat-input" placeholder="Describe what's happening..."
                 style="width: 100%; padding: 10px; border: 1px solid #e0e0e0; border-radius: 6px; font-size: 14px;">
          <button onclick="sendMessage()" style="width: 100%; margin-top: 10px; padding: 10px; 
                  background: #667eea; color: white; border: none; border-radius: 6px; cursor: pointer;">
            Get Guidance
          </button>
        </div>
      </div>
    `;

    const API_URL = 'https://your-api-domain.com';
    const API_KEY = 'sk-ant-your-key';
    const CHILD_ID = 'child-id-here';

    window.sendMessage = async function() {
      const input = document.getElementById('chat-input');
      const message = input.value.trim();
      if (!message) return;

      const messagesDiv = document.getElementById('chat-messages');
      messagesDiv.innerHTML += `<p><strong>You:</strong> ${message}</p>`;
      input.value = '';

      try {
        const response = await fetch(`${API_URL}/api/meltdown-support`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'api_key': API_KEY
          },
          body: JSON.stringify({
            child_id: CHILD_ID,
            message: message
          })
        });

        const data = await response.json();
        messagesDiv.innerHTML += `<p><strong>Companion:</strong><br>${data.response}</p>`;
        messagesDiv.scrollTop = messagesDiv.scrollHeight;
      } catch (error) {
        messagesDiv.innerHTML += `<p style="color: red;">Error: ${error.message}</p>`;
      }
    };
  })();
</script>
```

## Option 3: React Component

If you're using React:

```jsx
import React, { useState } from 'react';

function CareChatbot({ childId, apiKey, apiUrl }) {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSend = async () => {
    if (!input.trim()) return;

    setMessages([...messages, { role: 'parent', content: input }]);
    setLoading(true);

    try {
      const response = await fetch(`${apiUrl}/api/meltdown-support`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'api_key': apiKey
        },
        body: JSON.stringify({
          child_id: childId,
          message: input
        })
      });

      const data = await response.json();
      setMessages(prev => [...prev, { role: 'bot', content: data.response }]);
    } catch (error) {
      setMessages(prev => [...prev, { role: 'bot', content: `Error: ${error.message}` }]);
    }

    setInput('');
    setLoading(false);
  };

  return (
    <div className="care-chatbot">
      <div className="messages">
        {messages.map((msg, idx) => (
          <div key={idx} className={`message ${msg.role}`}>
            {msg.content}
          </div>
        ))}
        {loading && <div className="message loading">Getting guidance...</div>}
      </div>
      <div className="input-area">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSend()}
          placeholder="What's happening?"
          disabled={loading}
        />
        <button onClick={handleSend} disabled={loading}>
          {loading ? 'Loading...' : 'Get Guidance'}
        </button>
      </div>
    </div>
  );
}

export default CareChatbot;
```

## Option 4: Vue Component

If you're using Vue:

```vue
<template>
  <div class="care-chatbot">
    <div class="messages">
      <div v-for="(msg, idx) in messages" :key="idx" :class="['message', msg.role]">
        {{ msg.content }}
      </div>
      <div v-if="loading" class="message loading">Getting guidance...</div>
    </div>
    <div class="input-area">
      <input
        v-model="input"
        @keyup.enter="sendMessage"
        :disabled="loading"
        placeholder="What's happening?"
      />
      <button @click="sendMessage" :disabled="loading">
        {{ loading ? 'Loading...' : 'Get Guidance' }}
      </button>
    </div>
  </div>
</template>

<script>
export default {
  props: {
    childId: String,
    apiKey: String,
    apiUrl: String
  },
  data() {
    return {
      messages: [],
      input: '',
      loading: false
    };
  },
  methods: {
    async sendMessage() {
      if (!this.input.trim()) return;

      this.messages.push({ role: 'parent', content: this.input });
      this.loading = true;

      try {
        const response = await fetch(`${this.apiUrl}/api/meltdown-support`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'api_key': this.apiKey
          },
          body: JSON.stringify({
            child_id: this.childId,
            message: this.input
          })
        });

        const data = await response.json();
        this.messages.push({ role: 'bot', content: data.response });
      } catch (error) {
        this.messages.push({ role: 'bot', content: `Error: ${error.message}` });
      }

      this.input = '';
      this.loading = false;
    }
  }
};
</script>
```

## Option 5: WordPress Plugin

Create a simple WordPress shortcode:

```php
<?php
// Add to wp-content/plugins/autism-care-companion/plugin.php

function care_companion_shortcode($atts) {
  $atts = shortcode_atts([
    'child_id' => '',
    'api_key' => get_option('care_companion_api_key'),
    'api_url' => get_option('care_companion_api_url')
  ], $atts);

  ob_start();
  ?>
  <div id="care-companion-widget"></div>
  <script>
    const API_URL = '<?php echo $atts['api_url']; ?>';
    const API_KEY = '<?php echo $atts['api_key']; ?>';
    const CHILD_ID = '<?php echo $atts['child_id']; ?>';
    // Include the widget code from Option 2 here
  </script>
  <?php
  return ob_get_clean();
}

add_shortcode('care_companion', 'care_companion_shortcode');
?>
```

Use in WordPress:
```
[care_companion child_id="emma-123"]
```

## Hosting the API

### Recommended Platforms

| Platform | Ease | Cost | Scale |
|----------|------|------|-------|
| **Railway** | ⭐⭐⭐⭐ | $ | Good |
| **Render** | ⭐⭐⭐⭐ | $ | Good |
| **AWS Lambda** | ⭐⭐⭐ | $ | Excellent |
| **Google Cloud** | ⭐⭐⭐ | $ | Excellent |
| **Heroku** | ⭐⭐⭐⭐ | $$ | Good |

### Railway (Recommended for Beginners)

1. Push code to GitHub
2. Connect GitHub to Railway
3. Add `ANTHROPIC_API_KEY` environment variable
4. Deploy!

### Render

1. Sign up at render.com
2. Create new Web Service from Git
3. Set environment variables
4. Deploy!

## CORS Configuration

Add to `main.py` if your frontend is on a different domain:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-website.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## Security Notes

### API Key Management

❌ **DON'T**: Expose API key in frontend code  
✅ **DO**: Keep API key on backend/server only

```javascript
// WRONG - Exposes key to users
const API_KEY = 'sk-ant-...';

// RIGHT - Key on backend
const response = await fetch('/api/proxy', {
  method: 'POST',
  body: JSON.stringify({ message: userMessage })
});
```

### Backend Proxy

Create a proxy endpoint on your backend:

```python
@app.post("/api/proxy")
def proxy_to_companion(request):
    """Backend proxy to hide API key"""
    companion = AutismCareCompanion(api_key=os.getenv('ANTHROPIC_API_KEY'))
    return companion.get_chat_response(
        child_id=request.child_id,
        parent_message=request.message
    )
```

Then call from frontend:
```javascript
fetch('/api/proxy', { body: JSON.stringify({ message, child_id }) })
```

## Testing Integration

```bash
# Test API health
curl https://your-api.com/health

# Test chat endpoint
curl -X POST https://your-api.com/api/chat \
  -H "api_key: sk-ant-..." \
  -H "Content-Type: application/json" \
  -d '{"child_id":"test","message":"Hello"}'
```

## Support & Troubleshooting

- **CORS errors?** → Update `allow_origins` in main.py
- **Timeouts?** → Increase function timeout (Lambda: 60s+, Cloud Functions: 60s+)
- **API key errors?** → Verify key format and generate new one from console.anthropic.com
- **Storage issues?** → Migrate from JSON to database for production

---

Choose the integration option that best fits your website platform!
