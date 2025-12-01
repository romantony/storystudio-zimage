# API Key Setup Guide

## Current Status
Your endpoint is **deployed and working** without authentication. The API key feature is added but **optional** - it only activates when you set an API key in Modal.

## Option 1: Use Without API Key (Current)
Your endpoint works without any authentication:

```python
import requests

response = requests.post(
    "https://romantony--z-image-turbo-fastapi-app.modal.run/generate",
    json={"prompt": "A beautiful landscape", "seed": 42}
)
```

## Option 2: Enable API Key Protection

### Step 1: Generate a Strong API Key
```bash
# Generate a random API key (run this locally)
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Example output: `xK8pN2vQ4wR7mT9sL3hF6jG1bD5nP8cY`

### Step 2: Set API Key in Modal
```bash
# Create a Modal secret with your API key
modal secret create api-keys API_KEY=your_generated_key_here
```

Example:
```bash
modal secret create api-keys API_KEY=xK8pN2vQ4wR7mT9sL3hF6jG1bD5nP8cY
```

### Step 3: Update Deployment to Use Secret
Add the secret to your deployment:

```python
@app.function(
    image=image,
    secrets=[modal.Secret.from_name("api-keys")],
)
@modal.asgi_app()
def fastapi_app():
    # ... rest of code
```

### Step 4: Redeploy
```bash
modal deploy zimage_modal.py
```

### Step 5: Use With API Key
Once deployed with the secret, all requests must include the API key:

```python
import requests

headers = {
    "X-API-Key": "xK8pN2vQ4wR7mT9sL3hF6jG1bD5nP8cY"
}

response = requests.post(
    "https://romantony--z-image-turbo-fastapi-app.modal.run/generate",
    headers=headers,
    json={"prompt": "A beautiful landscape", "seed": 42}
)
```

Or with curl:
```bash
curl -X POST https://romantony--z-image-turbo-fastapi-app.modal.run/generate \
  -H "Content-Type: application/json" \
  -H "X-API-Key: xK8pN2vQ4wR7mT9sL3hF6jG1bD5nP8cY" \
  -d '{"prompt": "A beautiful sunset", "seed": 42}'
```

## Testing

### Check if API key is required:
```bash
curl https://romantony--z-image-turbo-fastapi-app.modal.run/
```

Response will show:
```json
{
  "status": "online",
  "model": "Z-Image-Turbo",
  "endpoints": ["/generate"],
  "auth": "No authentication"  // or "API key required"
}
```

### Test without API key (should fail if enabled):
```bash
curl -X POST https://romantony--z-image-turbo-fastapi-app.modal.run/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "test"}'
```

If API key is required, you'll get:
```json
{
  "detail": "Invalid or missing API key. Include 'X-API-Key' header."
}
```

### Test with API key (should succeed):
```bash
curl -X POST https://romantony--z-image-turbo-fastapi-app.modal.run/generate \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your_api_key_here" \
  -d '{"prompt": "A beautiful landscape", "seed": 42}'
```

## Security Best Practices

1. **Keep API keys secret** - Never commit them to git
2. **Use strong random keys** - At least 32 characters
3. **Rotate keys periodically** - Update the Modal secret
4. **Monitor usage** - Check Modal dashboard for activity
5. **Use different keys** - For different environments/clients

## Managing Multiple API Keys

If you need multiple API keys (for different users/apps), you can modify the code to check against a list:

```python
def verify_api_key(x_api_key: str = Header(None)):
    # Get comma-separated list of valid keys
    valid_keys = os.environ.get("API_KEY", "").split(",")
    
    if not valid_keys or not valid_keys[0]:
        return True
    
    if x_api_key is None or x_api_key not in valid_keys:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return True
```

Then set multiple keys:
```bash
modal secret create api-keys API_KEY=key1,key2,key3
```

## Revoking Access

To revoke all access:
```bash
# Delete the secret
modal secret delete api-keys

# Redeploy
modal deploy zimage_modal.py
```

## Current Setup

✅ **API key code is added**
✅ **Backward compatible** - works without API key
✅ **Easy to enable** - just set the Modal secret
✅ **Health check endpoint** - check auth status at `/`

**Decision:** Do you want to enable API key protection now, or keep it open for testing?
