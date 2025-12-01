# Z-Image Turbo on Modal

Deploy the Z-Image Turbo text-to-image model on Modal platform for fast, scalable inference.

## Model Information

**Z-Image Turbo** is a powerful and highly efficient image generation model with 6B parameters that delivers:
- ⚡️ Sub-second inference latency on enterprise GPUs
- 📸 Strong photorealistic image generation
- 📖 Accurate bilingual text rendering (English & Chinese)
- 🚀 Only 8 NFEs (Number of Function Evaluations) required
- 💾 Fits comfortably within 16GB VRAM

Model: [Tongyi-MAI/Z-Image-Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo)

## Setup

### 1. Install Modal

```bash
pip install modal
python -m modal setup
```

### 2. Deploy to Modal

```bash
modal deploy zimage_modal.py
```

## Usage

### CLI Usage

Generate an image using the command line:

```bash
modal run zimage_modal.py --prompt "A beautiful landscape with mountains and a lake" --output-path output.png --seed 42
```

### Python SDK Usage

```python
import modal

# Get reference to the deployed model
ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")

# Generate an image
with ZImageModel() as model:
    image_bytes = model.generate.remote(
        prompt="Young Chinese woman in red Hanfu, intricate embroidery",
        height=1024,
        width=1024,
        num_inference_steps=9,
        seed=42,
    )
    
    # Save the image
    with open("output.png", "wb") as f:
        f.write(image_bytes)
```

### Web API Usage

After deployment, Modal will provide a web endpoint URL. Use it to generate images via HTTP:

```bash
curl -X POST https://your-modal-url.modal.run \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "A beautiful sunset over the ocean",
    "height": 1024,
    "width": 1024,
    "num_inference_steps": 9,
    "seed": 42
  }'
```

Or with Python:

```python
import requests
import base64

response = requests.post(
    "https://your-modal-url.modal.run",
    json={
        "prompt": "A beautiful sunset over the ocean",
        "height": 1024,
        "width": 1024,
        "num_inference_steps": 9,
        "seed": 42,
    }
)

if response.status_code == 200:
    data = response.json()
    image_bytes = base64.b64decode(data["image"])
    
    with open("output.png", "wb") as f:
        f.write(image_bytes)
```

### Batch Generation

Generate multiple images at once:

```python
import modal

ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")

prompts = [
    "A cat sitting on a windowsill",
    "A futuristic city at night",
    "A peaceful forest scene",
]

with ZImageModel() as model:
    images = model.generate_batch.remote(
        prompts=prompts,
        seeds=[42, 43, 44],
    )
    
    for idx, image_bytes in enumerate(images):
        with open(f"output_{idx}.png", "wb") as f:
            f.write(image_bytes)
```

## Parameters

- `prompt` (str): Text description of the image to generate
- `height` (int): Image height (default: 1024)
- `width` (int): Image width (default: 1024)
- `num_inference_steps` (int): Number of inference steps (default: 9, results in 8 DiT forwards)
- `guidance_scale` (float): Guidance scale (default: 0.0 for Turbo models - should stay at 0)
- `seed` (int, optional): Random seed for reproducibility

## GPU Configuration

The deployment uses an A100 GPU (80GB) by default. You can modify the GPU configuration in `zimage_modal.py`:

```python
@app.cls(
    gpu=modal.gpu.A100(memory=40, count=1),  # Use A100-40GB
    # or
    gpu=modal.gpu.H100(count=1),  # Use H100 for faster inference
)
```

## Cost Optimization

- **Container Idle Timeout**: Set to 300 seconds (5 minutes) to keep the container warm
- **Model Caching**: Uses Modal volumes to cache the model and avoid re-downloading
- **GPU Selection**: Use A100-40GB for cost-effective inference, or H100 for maximum speed

## Example Prompts

```python
# Photorealistic
"Young Chinese woman in red Hanfu, intricate embroidery. Impeccable makeup, red floral forehead pattern."

# Text Rendering
"A sign that says 'HELLO WORLD' in large letters, hanging on a wall"

# Creative
"A steampunk robot playing a violin in a Victorian-era concert hall"

# Nature
"Misty mountain landscape at sunrise with a calm lake reflection"
```

## Troubleshooting

### Out of Memory
- Reduce image resolution: `height=768, width=768`
- Enable CPU offloading (slower but uses less VRAM):
  ```python
  self.pipe.enable_model_cpu_offload()
  ```

### Slow First Run
- The first generation after deployment will be slower due to model compilation
- Subsequent generations will be much faster

### Authentication Issues
If you need HuggingFace authentication:
```bash
modal secret create huggingface-secret HF_TOKEN=your_token_here
```

## Resources

- [Z-Image Official Site](https://tongyi-mai.github.io/Z-Image-blog/)
- [HuggingFace Model](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo)
- [Modal Documentation](https://modal.com/docs)
- [Diffusers Documentation](https://huggingface.co/docs/diffusers)

## License

The Z-Image model is released under the Apache 2.0 license.
