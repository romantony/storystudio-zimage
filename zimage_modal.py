"""
Z-Image Turbo Model Deployment on Modal
A fast text-to-image generation model with 6B parameters
Supports 8-step inference with sub-second latency
"""

import modal
import io
from pathlib import Path

# Create Modal app
app = modal.App("z-image-turbo")

# Define the image with all required dependencies
image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("git")  # Required for installing diffusers from GitHub
    .pip_install(
        "torch>=2.0.0",
        "torchvision",
        "git+https://github.com/huggingface/diffusers",  # Latest diffusers from source
        "transformers",
        "accelerate",
        "safetensors",
        "Pillow",
        "huggingface_hub",
        "fastapi",
        "pydantic",
    )
)

# Model configuration
MODEL_ID = "Tongyi-MAI/Z-Image-Turbo"
MODEL_CACHE_DIR = "/cache/models"

# Volume for model caching
volume = modal.Volume.from_name("z-image-models", create_if_missing=True)


@app.cls(
    image=image,
    gpu="A100-80GB",  # Can use "A100-40GB" or "H100" for faster inference
    timeout=600,
    volumes={MODEL_CACHE_DIR: volume},
    scaledown_window=300,
)
class ZImageModel:
    """Z-Image Turbo Model Class for Modal deployment"""

    @modal.enter()
    def load_model(self):
        """Load the Z-Image model on container startup"""
        import torch
        from diffusers import ZImagePipeline
        
        print("Loading Z-Image Turbo model...")
        
        # Load the pipeline with bfloat16 for optimal performance
        self.pipe = ZImagePipeline.from_pretrained(
            MODEL_ID,
            torch_dtype=torch.bfloat16,
            cache_dir=MODEL_CACHE_DIR,
            low_cpu_mem_usage=False,
        )
        self.pipe.to("cuda")
        
        # Optional: Enable Flash Attention for better efficiency
        try:
            self.pipe.transformer.set_attention_backend("flash")
            print("Flash Attention enabled")
        except Exception as e:
            print(f"Flash Attention not available: {e}")
        
        # Optional: Compile the model for faster inference (first run will be slower)
        # Uncomment the following line if you want to compile the model
        # self.pipe.transformer.compile()
        
        print("Model loaded successfully!")

    @modal.method()
    def generate(
        self,
        prompt: str,
        height: int = 1024,
        width: int = 1024,
        num_inference_steps: int = 9,  # Results in 8 DiT forwards
        guidance_scale: float = 0.0,   # Should be 0 for Turbo models
        seed: int = None,
    ) -> bytes:
        """
        Generate an image from a text prompt
        
        Args:
            prompt: Text description of the image to generate
            height: Image height (default: 1024)
            width: Image width (default: 1024)
            num_inference_steps: Number of inference steps (default: 9, results in 8 forwards)
            guidance_scale: Guidance scale (default: 0.0 for Turbo models)
            seed: Random seed for reproducibility (optional)
        
        Returns:
            Image as bytes (PNG format)
        """
        import torch
        from PIL import Image
        
        print(f"Generating image for prompt: {prompt}")
        
        # Set up generator with seed if provided
        generator = None
        if seed is not None:
            generator = torch.Generator("cuda").manual_seed(seed)
        
        # Generate the image
        image = self.pipe(
            prompt=prompt,
            height=height,
            width=width,
            num_inference_steps=num_inference_steps,
            guidance_scale=guidance_scale,
            generator=generator,
        ).images[0]
        
        # Convert PIL Image to bytes
        img_byte_arr = io.BytesIO()
        image.save(img_byte_arr, format='PNG')
        img_byte_arr.seek(0)
        
        print("Image generated successfully!")
        return img_byte_arr.getvalue()

    @modal.method()
    def generate_batch(
        self,
        prompts: list[str],
        height: int = 1024,
        width: int = 1024,
        num_inference_steps: int = 9,
        guidance_scale: float = 0.0,
        seeds: list[int] = None,
    ) -> list[bytes]:
        """
        Generate multiple images from multiple prompts
        
        Args:
            prompts: List of text descriptions
            height: Image height (default: 1024)
            width: Image width (default: 1024)
            num_inference_steps: Number of inference steps (default: 9)
            guidance_scale: Guidance scale (default: 0.0 for Turbo models)
            seeds: List of random seeds (optional)
        
        Returns:
            List of images as bytes (PNG format)
        """
        import torch
        
        results = []
        
        for idx, prompt in enumerate(prompts):
            seed = seeds[idx] if seeds and idx < len(seeds) else None
            
            generator = None
            if seed is not None:
                generator = torch.Generator("cuda").manual_seed(seed)
            
            image = self.pipe(
                prompt=prompt,
                height=height,
                width=width,
                num_inference_steps=num_inference_steps,
                guidance_scale=guidance_scale,
                generator=generator,
            ).images[0]
            
            img_byte_arr = io.BytesIO()
            image.save(img_byte_arr, format='PNG')
            img_byte_arr.seek(0)
            results.append(img_byte_arr.getvalue())
        
        print(f"Generated {len(results)} images successfully!")
        return results


# Web endpoint for REST API access
@app.function(
    image=image,
    secrets=[modal.Secret.from_name("api-keys")],
)
@modal.asgi_app()
def fastapi_app():
    from fastapi import FastAPI, HTTPException, Header, Depends
    from pydantic import BaseModel
    import base64
    import os
    
    web_app = FastAPI()
    
    # API Key validation
    # Set your API key via Modal secret: modal secret create api-keys API_KEY=your_secret_key_here
    def verify_api_key(x_api_key: str = Header(None)):
        """Verify API key from request header"""
        # Get API key from environment (set via Modal secret)
        valid_api_key = os.environ.get("API_KEY")
        
        # If no API key is set in environment, allow access (backward compatible)
        if not valid_api_key:
            return True
        
        # Check if API key matches
        if x_api_key is None or x_api_key != valid_api_key:
            raise HTTPException(
                status_code=401,
                detail="Invalid or missing API key. Include 'X-API-Key' header."
            )
        return True
    
    class GenerateRequest(BaseModel):
        prompt: str
        height: int = 1024
        width: int = 1024
        num_inference_steps: int = 9
        seed: int = None
    
    @web_app.get("/")
    def root():
        """Health check endpoint"""
        return {
            "status": "online",
            "model": "Z-Image-Turbo",
            "endpoints": ["/generate"],
            "auth": "API key required" if os.environ.get("API_KEY") else "No authentication"
        }
    
    @web_app.post("/generate")
    def generate_image(request: GenerateRequest, authenticated: bool = Depends(verify_api_key)):
        """
        Web endpoint for image generation
        
        Request body:
        {
            "prompt": "A beautiful landscape",
            "height": 1024,
            "width": 1024,
            "num_inference_steps": 9,
            "seed": 42
        }
        """
        if not request.prompt:
            raise HTTPException(status_code=400, detail="Prompt is required")
        
        try:
            model = ZImageModel()
            image_bytes = model.generate.remote(
                prompt=request.prompt,
                height=request.height,
                width=request.width,
                num_inference_steps=request.num_inference_steps,
                seed=request.seed,
            )
            
            # Encode image as base64 for JSON response
            image_base64 = base64.b64encode(image_bytes).decode('utf-8')
            
            return {
                "success": True,
                "image": image_base64,
                "format": "png",
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    return web_app


# CLI function for testing
@app.local_entrypoint()
def main(
    prompt: str = "Young Chinese woman in red Hanfu, intricate embroidery. Impeccable makeup, red floral forehead pattern.",
    output_path: str = "output.png",
    seed: int = 42,
):
    """
    CLI entry point for testing the model locally
    
    Usage:
        modal run zimage_modal.py --prompt "Your prompt here" --output-path output.png --seed 42
    """
    print(f"Generating image with prompt: {prompt}")
    
    model = ZImageModel()
    image_bytes = model.generate.remote(
        prompt=prompt,
        seed=seed,
    )
    
    # Save the image
    with open(output_path, "wb") as f:
        f.write(image_bytes)
    
    print(f"Image saved to {output_path}")
