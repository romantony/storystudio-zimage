"""
Test Z-Image endpoint with API key authentication
"""

import requests
import base64
from pathlib import Path

# Your API endpoint and key
ENDPOINT_URL = "https://romantony--z-image-turbo-fastapi-app.modal.run/generate"
API_KEY = "vIQUy-yLtjd9ZL5m-2x9695LnaJHb2Rv-7J3jR8XdMo"

def test_with_api_key():
    """Test image generation with API key"""
    print("=" * 70)
    print("Testing Z-Image with API Key Authentication")
    print("=" * 70)
    
    headers = {
        "X-API-Key": API_KEY
    }
    
    payload = {
        "prompt": "A beautiful sunset over mountains with golden light",
        "height": 1024,
        "width": 1024,
        "num_inference_steps": 9,
        "seed": 42
    }
    
    print(f"\nEndpoint: {ENDPOINT_URL}")
    print(f"API Key: {API_KEY[:20]}...")
    print(f"Prompt: {payload['prompt']}")
    print("\nSending authenticated request...\n")
    
    try:
        response = requests.post(
            ENDPOINT_URL,
            headers=headers,
            json=payload,
            timeout=120
        )
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get("success"):
                image_bytes = base64.b64decode(data["image"])
                output_path = Path("test_with_apikey.png")
                
                with open(output_path, "wb") as f:
                    f.write(image_bytes)
                
                print("\n✅ SUCCESS!")
                print(f"Image saved to: {output_path}")
                print(f"Image size: {len(image_bytes) / 1024:.2f} KB")
            else:
                print(f"\n❌ Error: {data}")
        else:
            print(f"\n❌ HTTP Error: {response.status_code}")
            print(f"Response: {response.json()}")
            
    except Exception as e:
        print(f"\n❌ Error: {e}")


def test_without_api_key():
    """Test that requests without API key are rejected"""
    print("\n" + "=" * 70)
    print("Testing WITHOUT API Key (should fail)")
    print("=" * 70)
    
    payload = {
        "prompt": "Test prompt",
        "seed": 42
    }
    
    print("\nSending request without API key...\n")
    
    try:
        response = requests.post(
            ENDPOINT_URL,
            json=payload,
            timeout=30
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 401:
            print("\n✅ Authentication working correctly!")
            print("Requests without API key are properly rejected.")
        else:
            print("\n⚠️ Unexpected response - authentication may not be working")
            
    except Exception as e:
        print(f"\n❌ Error: {e}")


def check_health():
    """Check API health endpoint"""
    print("\n" + "=" * 70)
    print("Checking API Health")
    print("=" * 70)
    
    health_url = "https://romantony--z-image-turbo-fastapi-app.modal.run/"
    
    try:
        response = requests.get(health_url, timeout=10)
        
        print(f"\nStatus Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("\n✅ API is online!")
            print(f"Status: {data.get('status')}")
            print(f"Model: {data.get('model')}")
            print(f"Endpoints: {data.get('endpoints')}")
            print(f"Authentication: {data.get('auth')}")
        else:
            print(f"\n⚠️ Unexpected status: {response.text}")
            
    except Exception as e:
        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    # Test 1: Check health
    check_health()
    
    # Test 2: Try without API key (should fail)
    test_without_api_key()
    
    # Test 3: Try with API key (should succeed)
    test_with_api_key()
    
    print("\n" + "=" * 70)
    print("All tests completed!")
    print("=" * 70)
