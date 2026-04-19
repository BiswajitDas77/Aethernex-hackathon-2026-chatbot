# Multiple API Keys / Fallback Support

Your Autism Care Companion chatbot now supports **automatic fallback to backup API keys**. This ensures better reliability in production by automatically switching to a backup key if the primary key hits rate limits or fails.

## How It Works

1. **Primary API Key** - Your main API key used by default
2. **Backup API Keys** - Up to N backup keys that are tried in order if the primary fails
3. **Automatic Fallback** - System automatically switches to the next key if one fails
4. **Transparent** - Parents don't see the key switching, just get a response

## Setting Up Multiple Keys

### Web Interface

1. Go to the **Settings** tab
2. Enter your **Primary API Key** (required)
3. In **Backup API Keys**, add comma-separated backup keys:
   ```
   sk-ant-backup1key, sk-ant-backup2key, sk-ant-backup3key
   ```
4. Click outside the field to save

### Environment Variables (Server)

Create your `.env` file:

```env
ANTHROPIC_API_KEY=sk-ant-your-primary-key
BACKUP_API_KEYS=sk-ant-backup1,sk-ant-backup2,sk-ant-backup3
```

Each backup key should be comma-separated.

### API Calls

When calling the API, pass keys in headers:

```bash
curl -X POST http://localhost:8000/api/meltdown-support \
  -H "api_key: sk-ant-primary-key" \
  -H "backup_api_keys: sk-ant-backup1,sk-ant-backup2" \
  -H "Content-Type: application/json" \
  -d '{
    "child_id": "emma-123",
    "message": "She\'s having a meltdown"
  }'
```

## Use Cases

### 1. Production Reliability
```
Primary: sk-ant-prod-key-1
Backup:  sk-ant-prod-key-2
Backup:  sk-ant-prod-key-3
```
If the first key hits rate limits, automatically switch to the second key.

### 2. Cost Optimization
```
Primary: sk-ant-shared-key (monthly budget: $100)
Backup:  sk-ant-contingency-key (only used if primary depleted)
```
Save money by using backup only when needed.

### 3. Team Fallback
```
Primary: sk-ant-team-budget
Backup:  sk-ant-founder-personal-key
```
Switch to founder's key if team budget is exceeded.

### 4. Multi-Account
```
Primary: Account A key
Backup:  Account B key (different Anthropic account)
Backup:  Account C key
```
Use multiple Anthropic accounts for higher combined limits.

## How Fallback Works

When a request is made:

1. **Try Primary Key**
   - If successful → return response
   - If fails → try next key

2. **Try Backup Keys in Order**
   - Keep trying until one works
   - If all fail → return error

3. **Automatic Switching**
   - No manual intervention needed
   - Parent doesn't see which key was used
   - Works transparently in background

## Error Handling

The system logs which key failed and which one succeeds:

```
API key #1 failed, trying backup #2...
API key #2 failed, trying backup #3...
API key #3 succeeded, using it.
```

If all keys fail:
```
Error: Unable to process request with any available API keys
```

## Rate Limit Management

### Anthropic Rate Limits

Each API key has rate limits:
- Requests per minute (RPM)
- Token per minute (TPM)
- Daily usage limits

When a key hits a limit, the system automatically tries the next one.

### Monitoring Usage

Track usage per key to understand:
- Which keys are exhausted fastest
- When you might need additional keys
- Cost per key

## Example: JavaScript Integration

```javascript
// Simple fallback setup
async function getCareResponse(childId, message) {
  const primaryKey = 'sk-ant-primary';
  const backupKeys = 'sk-ant-backup1,sk-ant-backup2';

  const response = await fetch('http://localhost:8000/api/meltdown-support', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'api_key': primaryKey,
      'backup_api_keys': backupKeys
    },
    body: JSON.stringify({
      child_id: childId,
      message: message
    })
  });

  const data = await response.json();
  return data.response;
}
```

## Example: Python Integration

```python
import requests

def get_support(child_id, message):
    url = "http://localhost:8000/api/meltdown-support"
    headers = {
        "api_key": "sk-ant-primary-key",
        "backup_api_keys": "sk-ant-backup1,sk-ant-backup2"
    }
    
    response = requests.post(
        url,
        headers=headers,
        json={
            "child_id": child_id,
            "message": message
        }
    )
    
    return response.json()['response']
```

## Best Practices

### 1. Balance Keys Across Accounts
- Don't put all budget in one key
- Spread across multiple Anthropic accounts
- Each account gets separate rate limits

### 2. Monitor Key Usage
- Track which keys are used most
- Identify which keys hit limits first
- Plan for capacity accordingly

### 3. Rotate Keys Regularly
- Regenerate old keys for security
- Remove compromised keys from backups
- Keep backup list fresh

### 4. Test Fallback
- Artificially fail primary key to test
- Verify system switches to backup
- Confirm response quality is same

### 5. Log Key Usage (Optional)
Add logging to track which key processed each request:

```python
def log_request(child_id, key_index):
    with open('key_usage.log', 'a') as f:
        f.write(f"{datetime.now()},{child_id},key_{key_index}\n")
```

## Troubleshooting

### "All keys failed"
- Verify all keys are valid (format: `sk-ant-...`)
- Check keys haven't been deleted from Anthropic console
- Test each key individually in console.anthropic.com

### "Header not recognized"
- Use exactly `backup_api_keys` (not `backup-api-keys`)
- Comma-separate keys with no spaces: `key1,key2,key3`
- Keys with spaces: `key1, key2, key3` (with spaces) won't parse correctly

### "Response slow when fallback triggers"
- Primary key is slow to fail (timeout)
- Consider shorter timeout settings
- Each key failure takes time

### "Only primary key is used"
- That's normal! Backup keys only activate on failure
- If primary works, backups aren't needed
- Check logs to see if fallbacks ever trigger

## Security Notes

⚠️ **Important:**
- Never expose API keys in frontend code
- Always use backend proxy in production
- Rotate keys regularly
- Use different keys for different environments

### Secure Pattern (Recommended)

```
User Device
    ↓
Your Website (Frontend)
    ↓
Your Backend (Has API keys)
    ↓
Anthropic API
```

Backend holds the keys, frontend just sends messages.

## FAQ

**Q: Can I have unlimited backup keys?**  
A: Yes, you can add as many as needed (comma-separated).

**Q: Will response quality change if fallback is used?**  
A: No, all keys use the same Claude model and produce identical results.

**Q: Do backup keys count toward concurrency limits?**  
A: Depends on your Anthropic account. Single account = shared limit. Different account = separate limit.

**Q: Can I manually choose which key to use?**  
A: Currently auto-fallback only. For manual selection, provide the API key directly.

**Q: What if I only have 1 key?**  
A: Leave backup keys empty - system works normally with just primary.

**Q: Are backup keys used in order?**  
A: Yes, strictly left-to-right order as you list them.

---

## Production Deployment Checklist

- [ ] Set primary key to main account
- [ ] Add 2+ backup keys from different accounts (if possible)
- [ ] Test fallback with artificial failure
- [ ] Monitor usage across keys
- [ ] Set up alerts for key failures
- [ ] Document backup key rotation schedule
- [ ] Train team on key management

---

**Ready to scale?** Add those backup keys and enjoy worry-free reliability! 🚀
