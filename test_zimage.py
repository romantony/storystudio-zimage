"""
Test script for Z-Image Modal deployment
Run this locally to test the deployed model
"""

import modal
import base64
from pathlib import Path


def test_single_generation():
    """Test single image generation"""
    print("Testing single image generation...")
    
    # Get reference to the deployed model
    ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")
    
    prompt = "Young Chinese woman in red Hanfu, intricate embroidery. Impeccable makeup, red floral forehead pattern. Elaborate high bun, golden phoenix headdress, red flowers, beads."
    
    with ZImageModel() as model:
        image_bytes = model.generate.remote(
            prompt=prompt,
            height=1024,
            width=1024,
            num_inference_steps=9,
            seed=42,
        )
        
        # Save the image
        output_path = Path("test_output_single.png")
        with open(output_path, "wb") as f:
            f.write(image_bytes)
        
        print(f"✓ Single image saved to {output_path}")


def test_batch_generation():
    """Test batch image generation"""
    print("\nTesting batch image generation...")
    
    ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")
    
    prompts = [
        "A serene mountain landscape at sunset with golden light",
        "A futuristic cyberpunk city with neon lights at night",
        "A cute cat sitting by a window watching the rain",
    ]
    
    with ZImageModel() as model:
        images = model.generate_batch.remote(
            prompts=prompts,
            height=1024,
            width=1024,
            num_inference_steps=9,
            seeds=[42, 43, 44],
        )
        
        # Save the images
        for idx, image_bytes in enumerate(images):
            output_path = Path(f"test_output_batch_{idx}.png")
            with open(output_path, "wb") as f:
                f.write(image_bytes)
            print(f"✓ Batch image {idx} saved to {output_path}")


def test_web_endpoint(endpoint_url: str):
    """Test the web endpoint"""
    print(f"\nTesting web endpoint at {endpoint_url}...")
    
    import requests
    
    response = requests.post(
        endpoint_url,
        json={
            "prompt": "A beautiful sunset over the ocean with palm trees",
            "height": 1024,
            "width": 1024,
            "num_inference_steps": 9,
            "seed": 42,
        },
        timeout=60,
    )
    
    if response.status_code == 200:
        data = response.json()
        if data.get("success"):
            image_bytes = base64.b64decode(data["image"])
            
            output_path = Path("test_output_web.png")
            with open(output_path, "wb") as f:
                f.write(image_bytes)
            
            print(f"✓ Web endpoint image saved to {output_path}")
        else:
            print(f"✗ Error from endpoint: {data.get('error')}")
    else:
        print(f"✗ HTTP Error: {response.status_code}")
        print(response.text)


def test_different_resolutions():
    """Test different image resolutions"""
    print("\nTesting different resolutions...")
    
    ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")
    
    resolutions = [
        (512, 512, "square_small"),
        (768, 768, "square_medium"),
        (1024, 1024, "square_large"),
        (1024, 768, "landscape"),
        (768, 1024, "portrait"),
    ]
    
    prompt = "A beautiful flower garden in spring"
    
    with ZImageModel() as model:
        for height, width, name in resolutions:
            print(f"  Generating {name} ({width}x{height})...")
            image_bytes = model.generate.remote(
                prompt=prompt,
                height=height,
                width=width,
                num_inference_steps=9,
                seed=42,
            )
            
            output_path = Path(f"test_output_{name}.png")
            with open(output_path, "wb") as f:
                f.write(image_bytes)
            print(f"  ✓ {name} saved to {output_path}")


if __name__ == "__main__":
    print("=" * 60)
    print("Z-Image Modal Deployment Tests")
    print("=" * 60)
    
    try:
        # Test 1: Single generation
        test_single_generation()
        
        # Test 2: Batch generation
        test_batch_generation()
        
        # Test 3: Different resolutions
        test_different_resolutions()
        
        # Test 4: Web endpoint (you'll need to provide the URL)
        # Uncomment and add your endpoint URL after deployment
        # test_web_endpoint("https://your-username--z-image-turbo-generate-image.modal.run")
        
        print("\n" + "=" * 60)
        print("All tests completed!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
