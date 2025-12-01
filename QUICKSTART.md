# Quick Start Guide for Z-Image on Modal

## 1. Prerequisites

- Python 3.11+
- Modal account (sign up at https://modal.com)
- Modal CLI configured

## 2. Installation

Already completed! You have:
- ✓ Modal installed
- ✓ Modal authenticated

## 3. Deploy the Model

```bash
cd c:\runpod\storystudio_zimage
modal deploy zimage_modal.py
```

This will:
- Build the container image with all dependencies
- Download the Z-Image-Turbo model (~33GB)
- Deploy to Modal's infrastructure
- Provide you with endpoint URLs

**Note**: First deployment will take 10-15 minutes to download the model.

## 4. Test the Deployment

### CLI Test
```bash
modal run zimage_modal.py --prompt "A beautiful sunset over mountains" --output-path test.png
```

### Python Test
```bash
python test_zimage.py
```

### Run Examples
```bash
python examples.py
```

## 5. Use the Deployed Model

### From Python
```python
import modal

ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")

with ZImageModel() as model:
    image_bytes = model.generate.remote(
        prompt="Your prompt here",
        seed=42
    )
    
    with open("output.png", "wb") as f:
        f.write(image_bytes)
```

### From Web API
After deployment, Modal provides a web endpoint URL. Use it like:

```python
import requests
import base64

response = requests.post(
    "https://your-endpoint-url.modal.run",
    json={
        "prompt": "A beautiful landscape",
        "seed": 42
    }
)

image_bytes = base64.b64decode(response.json()["image"])
```

## 6. Monitor & Manage

View your deployments:
```bash
modal app list
```

View logs:
```bash
modal app logs z-image-turbo
```

Stop the app:
```bash
modal app stop z-image-turbo
```

## Cost Optimization Tips

1. **Container Idle Timeout**: Currently set to 5 minutes to keep the model warm
2. **GPU Selection**: Using A100-80GB for best performance. Can switch to A100-40GB for lower cost
3. **Volume Caching**: Model is cached in a Modal volume to avoid re-downloading

## GPU Options

Edit `zimage_modal.py` to change GPU:

```python
# Current (best performance, higher cost)
gpu=modal.gpu.A100(memory=80, count=1)

# Budget option (fits in 40GB)
gpu=modal.gpu.A100(memory=40, count=1)

# Maximum speed
gpu=modal.gpu.H100(count=1)
```

## Troubleshooting

### Model not found
- Ensure you ran `modal deploy` first
- Check app name: `modal app list`

### Out of memory
- Reduce image size: `height=768, width=768`
- Use smaller GPU or enable CPU offloading

### Slow first generation
- Normal! Model compilation happens on first run
- Subsequent generations will be much faster (~1 second)

## Files Created

- `zimage_modal.py` - Main deployment file
- `requirements.txt` - Python dependencies
- `test_zimage.py` - Test script
- `examples.py` - Usage examples
- `README.md` - Full documentation
- `QUICKSTART.md` - This file

## Next Steps

1. Deploy: `modal deploy zimage_modal.py`
2. Test: `python test_zimage.py`
3. Explore: `python examples.py`
4. Build your application using the deployed model!

## Support

- Modal Docs: https://modal.com/docs
- Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Issues: Check Modal dashboard for logs
