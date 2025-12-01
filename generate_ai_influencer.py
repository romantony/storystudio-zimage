"""
Generate image with specific prompt for AI influencer
"""

import requests
import base64
from pathlib import Path
from datetime import datetime

# Your deployed endpoint URL
ENDPOINT_URL = "https://romantony--z-image-turbo-fastapi-app.modal.run/generate"

def generate_ai_influencer():
    """Generate AI influencer image"""
    
    prompt = """A hyper-realistic 25-year-old female AI influencer with warm light-brown skin, oval face, sharp defined jawline, almond-shaped dark brown eyes, long straight black hair with a center part flowing in the sea breeze, naturally full eyebrows, soft nude makeup, soft glossy lips, relaxed confident expression, slim-athletic build, lounging on the sun deck of a sleek white luxury yacht, holding a glass of sparkling champagne in one hand, gentle ocean waves and distant horizon in the background, late afternoon golden sunlight reflecting on the water, subtle lens flare, clean modern yacht details, 4K ultra detailed, luxury lifestyle Instagram influencer aesthetic, shallow depth of field, crisp focus on her face and glass of champagne"""
    
    payload = {
        "prompt": prompt,
        "height": 1024,
        "width": 1024,
        "num_inference_steps": 9,
        "seed": 42  # Use same seed for reproducible results
    }
    
    print("=" * 80)
    print("Generating AI Influencer Image")
    print("=" * 80)
    print(f"\nEndpoint: {ENDPOINT_URL}")
    print(f"\nPrompt: {prompt[:100]}...")
    print(f"\nResolution: {payload['width']}x{payload['height']}")
    print(f"Seed: {payload['seed']}")
    print("\nSending request...")
    print("-" * 80)
    
    try:
        response = requests.post(
            ENDPOINT_URL,
            json=payload,
            timeout=120  # 2 minutes timeout
        )
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get("success"):
                # Decode the base64 image
                image_bytes = base64.b64decode(data["image"])
                
                # Generate filename with timestamp
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_path = Path(f"ai_influencer_{timestamp}.png")
                
                # Save the image
                with open(output_path, "wb") as f:
                    f.write(image_bytes)
                
                print("\n" + "=" * 80)
                print("✅ SUCCESS!")
                print("=" * 80)
                print(f"Image saved to: {output_path}")
                print(f"Image format: {data.get('format', 'png')}")
                print(f"Image size: {len(image_bytes) / 1024:.2f} KB")
                print(f"File size: {output_path.stat().st_size / 1024:.2f} KB")
                print("\nYou can now open the image to view the result!")
                
                return output_path
            else:
                print(f"\n❌ Error in response: {data}")
                return None
        else:
            print(f"\n❌ HTTP Error: {response.status_code}")
            print(f"Response: {response.text}")
            return None
            
    except requests.exceptions.Timeout:
        print("\n❌ Request timed out.")
        print("The server might be busy. Try again in a moment.")
        return None
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return None


def generate_multiple_variations():
    """Generate multiple variations with different seeds"""
    
    prompt = """A hyper-realistic 25-year-old female AI influencer with warm light-brown skin, oval face, sharp defined jawline, almond-shaped dark brown eyes, long straight black hair with a center part flowing in the sea breeze, naturally full eyebrows, soft nude makeup, soft glossy lips, relaxed confident expression, slim-athletic build, lounging on the sun deck of a sleek white luxury yacht, holding a glass of sparkling champagne in one hand, gentle ocean waves and distant horizon in the background, late afternoon golden sunlight reflecting on the water, subtle lens flare, clean modern yacht details, 4K ultra detailed, luxury lifestyle Instagram influencer aesthetic, shallow depth of field, crisp focus on her face and glass of champagne"""
    
    seeds = [42, 123, 456, 789]  # Different seeds for variations
    
    print("\n" + "=" * 80)
    print("Generating Multiple Variations")
    print("=" * 80)
    print(f"Creating {len(seeds)} variations with different seeds...")
    
    results = []
    
    for i, seed in enumerate(seeds, 1):
        print(f"\n[{i}/{len(seeds)}] Generating variation with seed {seed}...")
        
        payload = {
            "prompt": prompt,
            "height": 1024,
            "width": 1024,
            "num_inference_steps": 9,
            "seed": seed
        }
        
        try:
            response = requests.post(ENDPOINT_URL, json=payload, timeout=120)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("success"):
                    image_bytes = base64.b64decode(data["image"])
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    output_path = Path(f"ai_influencer_var{i}_seed{seed}_{timestamp}.png")
                    
                    with open(output_path, "wb") as f:
                        f.write(image_bytes)
                    
                    print(f"✅ Saved: {output_path}")
                    results.append(output_path)
                else:
                    print(f"❌ Failed for seed {seed}")
            else:
                print(f"❌ HTTP {response.status_code} for seed {seed}")
                
        except Exception as e:
            print(f"❌ Error for seed {seed}: {e}")
    
    print("\n" + "=" * 80)
    print(f"Generated {len(results)} variations successfully!")
    print("=" * 80)
    
    return results


if __name__ == "__main__":
    # Generate single image
    result = generate_ai_influencer()
    
    # Uncomment to generate multiple variations
    # print("\n\nWould you like to generate variations? (This will take a few minutes)")
    # variations = generate_multiple_variations()
