"""
Configuration options for Z-Image Modal deployment
Modify these settings based on your needs
"""

# GPU Configuration Options
# Uncomment the desired GPU configuration in zimage_modal.py

GPU_CONFIGS = {
    # Best performance, highest cost
    "a100_80gb": {
        "gpu": 'gpu="A100-80GB"',
        "estimated_cost_per_hour": "$4.00",
        "memory": "80GB",
        "best_for": "Production, maximum speed, large batches",
    },
    
    # Balanced option
    "a100_40gb": {
        "gpu": 'gpu="A100-40GB"',
        "estimated_cost_per_hour": "$2.50",
        "memory": "40GB",
        "best_for": "Development, moderate usage",
    },
    
    # Maximum speed
    "h100": {
        "gpu": 'gpu="H100"',
        "estimated_cost_per_hour": "$6.00+",
        "memory": "80GB",
        "best_for": "Maximum inference speed, critical production",
    },
    
    # Budget option (requires optimization)
    "a10g": {
        "gpu": 'gpu="A10G"',
        "estimated_cost_per_hour": "$1.00",
        "memory": "24GB",
        "best_for": "Testing, low budget (may need smaller resolutions)",
        "note": "May require resolution reduction or CPU offloading",
    },
}


# Model Configuration
MODEL_CONFIG = {
    "model_id": "Tongyi-MAI/Z-Image-Turbo",
    "model_size_gb": 33,
    "dtype": "bfloat16",  # torch.bfloat16
    "default_steps": 9,  # Results in 8 DiT forwards
    "guidance_scale": 0.0,  # Must be 0 for Turbo models
}


# Image Generation Defaults
IMAGE_DEFAULTS = {
    "height": 1024,
    "width": 1024,
    "num_inference_steps": 9,
    "guidance_scale": 0.0,
}


# Supported Resolutions
# Model performs best at these resolutions
SUPPORTED_RESOLUTIONS = {
    "square": [
        (512, 512),   # Small, faster
        (768, 768),   # Medium
        (1024, 1024), # Large, default
    ],
    "landscape": [
        (1024, 768),
        (1280, 720),
        (1024, 576),
    ],
    "portrait": [
        (768, 1024),
        (720, 1280),
        (576, 1024),
    ],
}


# Container Settings
CONTAINER_CONFIG = {
    "timeout": 600,  # 10 minutes max per request
    "scaledown_window": 300,  # Keep warm for 5 minutes (renamed from container_idle_timeout)
    "enable_memory_snapshot": True,  # Faster cold starts
}


# Optimization Flags
OPTIMIZATION = {
    "compile_model": False,  # Set True for faster inference (slower first run)
    "enable_flash_attention": True,  # Use Flash Attention if available
    "cpu_offload": False,  # Set True for memory-constrained GPUs
    "low_cpu_mem_usage": False,  # Memory optimization during model loading
}


# Volume Configuration
VOLUME_CONFIG = {
    "name": "z-image-models",
    "cache_dir": "/cache/models",
}


# Example Prompts for Testing
EXAMPLE_PROMPTS = {
    "photorealistic": "Young Chinese woman in red Hanfu, intricate embroidery. Impeccable makeup, red floral forehead pattern.",
    "landscape": "Serene mountain landscape at sunrise with misty valleys and golden light",
    "architecture": "Modern minimalist house with large windows, surrounded by nature, architectural photography",
    "text_rendering": "A neon sign that says 'OPEN 24/7' in bright letters, hanging in a city street at night",
    "fantasy": "Ancient dragon perched on a mountain peak, breathing fire into the sky, epic fantasy art",
    "bilingual": "Traditional Chinese storefront with sign reading '茶馆 TEA HOUSE', red lanterns, vintage design",
}


# API Response Configuration
API_CONFIG = {
    "return_format": "base64",  # or "url" if using cloud storage
    "max_batch_size": 10,  # Maximum prompts per batch request
    "include_metadata": True,  # Include generation parameters in response
}


# Logging Configuration
LOGGING = {
    "log_prompts": True,
    "log_generation_time": True,
    "log_gpu_memory": False,
}


def print_config_info():
    """Print configuration information"""
    print("=" * 70)
    print("Z-Image Modal Deployment Configuration")
    print("=" * 70)
    
    print("\n📊 GPU Options:")
    for name, config in GPU_CONFIGS.items():
        print(f"\n  {name.upper()}")
        print(f"    Cost: {config['estimated_cost_per_hour']}/hour")
        print(f"    Memory: {config['memory']}")
        print(f"    Best for: {config['best_for']}")
        if 'note' in config:
            print(f"    Note: {config['note']}")
    
    print("\n\n🖼️ Default Image Settings:")
    print(f"  Resolution: {IMAGE_DEFAULTS['width']}x{IMAGE_DEFAULTS['height']}")
    print(f"  Steps: {IMAGE_DEFAULTS['num_inference_steps']}")
    print(f"  Guidance Scale: {IMAGE_DEFAULTS['guidance_scale']}")
    
    print("\n\n📐 Supported Resolutions:")
    for category, resolutions in SUPPORTED_RESOLUTIONS.items():
        print(f"  {category.capitalize()}:")
        for res in resolutions:
            print(f"    {res[0]}x{res[1]}")
    
    print("\n\n⚙️ Optimization Settings:")
    for key, value in OPTIMIZATION.items():
        status = "✓ Enabled" if value else "✗ Disabled"
        print(f"  {key}: {status}")
    
    print("\n" + "=" * 70)


if __name__ == "__main__":
    print_config_info()
