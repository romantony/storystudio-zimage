"""
Quick test script for the deployed Z-Image Modal endpoint
"""

import requests
import base64
import json
from pathlib import Path

# Your deployed endpoint URL
ENDPOINT_URL = "https://romantony--z-image-turbo-fastapi-app.modal.run/generate"

def test_basic_generation():
    """Test basic image generation"""
    print("Testing basic image generation...")
    print(f"Endpoint: {ENDPOINT_URL}")
    print("-" * 60)
    
    payload = {
        "prompt": "A beautiful sunset over mountains with golden light",
        "height": 1024,
        "width": 1024,
        "num_inference_steps": 9,
        "seed": 42
    }
    
    print(f"Sending request with prompt: '{payload['prompt']}'")
    print("This may take 10-15 minutes on first run (downloading model)...")
    print("Subsequent runs will be ~1-2 seconds.")
    print()
    
    try:
        response = requests.post(
            ENDPOINT_URL,
            json=payload,
            timeout=900  # 15 minutes for first run
        )
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get("success"):
                # Decode the base64 image
                image_bytes = base64.b64decode(data["image"])
                
                # Save the image
                output_path = Path("test_api_output.png")
                with open(output_path, "wb") as f:
                    f.write(image_bytes)
                
                print(f"✅ Success! Image saved to: {output_path}")
                print(f"   Image format: {data.get('format', 'png')}")
                print(f"   Image size: {len(image_bytes) / 1024:.2f} KB")
            else:
                print(f"❌ Error: {data}")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            print(f"   Response: {response.text}")
            
    except requests.exceptions.Timeout:
        print("❌ Request timed out. The model might still be loading.")
        print("   Try again in a few minutes.")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()


def test_small_image():
    """Test with smaller resolution for faster generation"""
    print("\n" + "=" * 60)
    print("Testing with smaller resolution (512x512)...")
    print("-" * 60)
    
    payload = {
        "prompt": "A cute cat sitting by a window",
        "height": 512,
        "width": 512,
        "num_inference_steps": 9,
        "seed": 123
    }
    
    print(f"Sending request with prompt: '{payload['prompt']}'")
    
    try:
        response = requests.post(
            ENDPOINT_URL,
            json=payload,
            timeout=120
        )
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get("success"):
                image_bytes = base64.b64decode(data["image"])
                output_path = Path("test_api_small.png")
                with open(output_path, "wb") as f:
                    f.write(image_bytes)
                
                print(f"✅ Success! Image saved to: {output_path}")
                print(f"   Image size: {len(image_bytes) / 1024:.2f} KB")
            else:
                print(f"❌ Error: {data}")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            print(f"   Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Error: {e}")


def test_error_handling():
    """Test error handling with invalid request"""
    print("\n" + "=" * 60)
    print("Testing error handling (empty prompt)...")
    print("-" * 60)
    
    payload = {
        "prompt": "",  # Empty prompt should fail
    }
    
    try:
        response = requests.post(
            ENDPOINT_URL,
            json=payload,
            timeout=30
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 400:
            print("✅ Error handling works correctly!")
        else:
            print("⚠️  Unexpected response")
            
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    print("=" * 60)
    print("Z-Image Modal Endpoint Test")
    print("=" * 60)
    print()
    
    # Test 1: Basic generation
    test_basic_generation()
    
    # Test 2: Smaller image (faster)
    # Uncomment after first test succeeds
    # test_small_image()
    
    # Test 3: Error handling
    # test_error_handling()
    
    print("\n" + "=" * 60)
    print("Testing complete!")
    print("=" * 60)
