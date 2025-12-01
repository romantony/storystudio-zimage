# Z-Image API Usage Guide

## Overview
Complete guide for using the Z-Image Turbo API to generate consistent AI influencer images and integrate with video generation workflows.

---

## API Authentication

### API Key
```
vIQUy-yLtjd9ZL5m-2x9695LnaJHb2Rv-7J3jR8XdMo
```

**Security:** Store in `.api_key` file or environment variable. Never commit to public repositories.

---

## API Endpoints

### Base URL
```
https://romantony--z-image-turbo-fastapi-app.modal.run
```

### 1. Health Check
**Endpoint:** `GET /`

```bash
curl https://romantony--z-image-turbo-fastapi-app.modal.run/
```

**Response:**
```json
{
  "status": "online",
  "model": "Z-Image-Turbo-6B",
  "endpoints": ["/generate"],
  "auth": "API key required"
}
```

---

### 2. Generate Image
**Endpoint:** `POST /generate`

**Headers:**
```
X-API-Key: vIQUy-yLtjd9ZL5m-2x9695LnaJHb2Rv-7J3jR8XdMo
Content-Type: application/json
```

**Parameters:**

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `prompt` | string | Yes | - | Text description of the image to generate |
| `num_inference_steps` | integer | No | 9 | Number of denoising steps (4-50) |
| `guidance_scale` | float | No | 3.5 | Prompt adherence strength (1.0-10.0) |
| `width` | integer | No | 1024 | Image width in pixels |
| `height` | integer | No | 1024 | Image height in pixels |
| `seed` | integer | No | random | Random seed for reproducibility |

---

## Usage Examples

### Python Example
```python
import requests
import base64
from pathlib import Path

API_URL = "https://romantony--z-image-turbo-fastapi-app.modal.run/generate"
API_KEY = "vIQUy-yLtjd9ZL5m-2x9695LnaJHb2Rv-7J3jR8XdMo"

def generate_image(prompt, seed=None, width=1024, height=1024):
    """Generate image with Z-Image API"""
    
    payload = {
        "prompt": prompt,
        "num_inference_steps": 9,
        "guidance_scale": 3.5,
        "width": width,
        "height": height
    }
    
    if seed is not None:
        payload["seed"] = seed
    
    headers = {"X-API-Key": API_KEY}
    response = requests.post(API_URL, json=payload, headers=headers)
    
    if response.status_code == 200:
        result = response.json()
        image_bytes = base64.b64decode(result["image"])
        
        # Save image
        output_path = "output.png"
        with open(output_path, "wb") as f:
            f.write(image_bytes)
        
        print(f"✅ Image generated: {output_path}")
        print(f"   Seed: {result.get('seed', 'N/A')}")
        return output_path
    else:
        print(f"❌ Error {response.status_code}: {response.json()}")
        return None

# Example usage
generate_image(
    prompt="Professional portrait of a confident woman, business attire, studio lighting",
    seed=42
)
```

---

### cURL Example
```bash
curl -X POST https://romantony--z-image-turbo-fastapi-app.modal.run/generate \
  -H "X-API-Key: vIQUy-yLtjd9ZL5m-2x9695LnaJHb2Rv-7J3jR8XdMo" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Professional portrait of a confident woman, business attire, studio lighting",
    "seed": 42,
    "width": 1024,
    "height": 1024
  }' | jq -r '.image' | base64 -d > output.png
```

---

### JavaScript Example
```javascript
const API_URL = "https://romantony--z-image-turbo-fastapi-app.modal.run/generate";
const API_KEY = "vIQUy-yLtjd9ZL5m-2x9695LnaJHb2Rv-7J3jR8XdMo";

async function generateImage(prompt, seed = null) {
    const payload = {
        prompt: prompt,
        num_inference_steps: 9,
        guidance_scale: 3.5,
        width: 1024,
        height: 1024
    };
    
    if (seed !== null) {
        payload.seed = seed;
    }
    
    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {
                'X-API-Key': API_KEY,
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });
        
        const result = await response.json();
        
        if (response.ok) {
            // Decode base64 image
            const imageBuffer = Buffer.from(result.image, 'base64');
            require('fs').writeFileSync('output.png', imageBuffer);
            console.log('✅ Image generated: output.png');
            console.log(`   Seed: ${result.seed}`);
        } else {
            console.error('❌ Error:', result);
        }
    } catch (error) {
        console.error('❌ Request failed:', error);
    }
}

// Example usage
generateImage(
    "Professional portrait of a confident woman, business attire, studio lighting",
    42
);
```

---

## Character Consistency Guide

### Why Consistency Matters
For AI influencers or video series, maintaining the same character appearance across all content is crucial for brand recognition and audience connection.

---

## Method 1: Master Character with Fixed Seed (Recommended)

### Step 1: Create Master Character

```python
class CharacterCreator:
    def __init__(self, api_key):
        self.api_url = "https://romantony--z-image-turbo-fastapi-app.modal.run/generate"
        self.api_key = api_key
    
    def create_master_character(self, character_profile, save_name):
        """
        Create a master reference character with detailed specifications
        
        Args:
            character_profile: Detailed character description
            save_name: Filename to save (e.g., "emma_master.png")
        """
        
        payload = {
            "prompt": character_profile,
            "seed": 42,  # Fixed seed for reproducibility
            "width": 1024,
            "height": 1024,
            "num_inference_steps": 9,
            "guidance_scale": 3.5
        }
        
        headers = {"X-API-Key": self.api_key}
        response = requests.post(self.api_url, json=payload, headers=headers)
        
        if response.status_code == 200:
            result = response.json()
            image_bytes = base64.b64decode(result["image"])
            
            with open(save_name, "wb") as f:
                f.write(image_bytes)
            
            print(f"✅ Master character created: {save_name}")
            print(f"   Seed used: {result.get('seed')}")
            print(f"   Save this seed for future regenerations!")
            
            # Save metadata
            metadata = {
                "prompt": character_profile,
                "seed": result.get("seed"),
                "created": "2025-12-01"
            }
            
            import json
            with open(save_name.replace('.png', '_metadata.json'), 'w') as f:
                json.dump(metadata, f, indent=2)
            
            return save_name, result.get("seed")
        else:
            print(f"❌ Error: {response.status_code}")
            return None, None

# Example: Create your AI influencer
creator = CharacterCreator("vIQUy-yLtjd9ZL5m-2x9695LnaJHb2Rv-7J3jR8XdMo")

# Detailed character profile
emma_profile = """
Professional portrait of Emma Chen, 28-year-old Asian-American tech entrepreneur,
shoulder-length black hair with subtle brown highlights, side-parted,
warm brown eyes, warm medium skin tone, natural makeup with defined eyebrows,
confident friendly smile, wearing navy blue blazer over white blouse,
minimal jewelry (small silver earrings), neutral gray background,
soft professional studio lighting, looking directly at camera,
photorealistic portrait photography, 8k quality, professional headshot
"""

# Create master character
master_file, seed = creator.create_master_character(emma_profile, "emma_master.png")
```

---

## Method 2: Character Variation Library

Create multiple consistent angles/expressions of the same character:

```python
def create_character_library(base_profile, character_name, seed):
    """
    Generate a library of consistent character poses
    
    Args:
        base_profile: Core character features (keep consistent)
        character_name: Name for file naming
        seed: Fixed seed for consistency
    """
    
    # Define variations while keeping core features
    variations = {
        "front_neutral": {
            "modifier": "front view, neutral expression, professional",
            "description": "Default reference"
        },
        "front_smile": {
            "modifier": "front view, warm friendly smile, engaging",
            "description": "For happy/enthusiastic content"
        },
        "three_quarter": {
            "modifier": "three-quarter angle view, slight smile, professional",
            "description": "For dynamic shots"
        },
        "side_profile": {
            "modifier": "side profile view, thoughtful expression",
            "description": "For artistic shots"
        },
        "speaking": {
            "modifier": "front view, mouth slightly open as if speaking, animated",
            "description": "For video thumbnails"
        }
    }
    
    library = {}
    
    for var_name, var_info in variations.items():
        # Combine base profile with variation
        full_prompt = f"{base_profile}, {var_info['modifier']}"
        
        payload = {
            "prompt": full_prompt,
            "seed": seed,  # Same seed for consistency
            "width": 1024,
            "height": 1024
        }
        
        headers = {"X-API-Key": API_KEY}
        response = requests.post(API_URL, json=payload, headers=headers)
        
        if response.status_code == 200:
            result = response.json()
            image_bytes = base64.b64decode(result["image"])
            
            filename = f"{character_name}_{var_name}.png"
            with open(filename, "wb") as f:
                f.write(image_bytes)
            
            library[var_name] = {
                "file": filename,
                "description": var_info["description"],
                "prompt": full_prompt
            }
            
            print(f"✅ Created: {filename} - {var_info['description']}")
    
    # Save library index
    import json
    with open(f"{character_name}_library.json", "w") as f:
        json.dump(library, f, indent=2)
    
    return library

# Example: Create Emma's character library
emma_base = """
Emma Chen, 28-year-old Asian-American woman,
shoulder-length black hair, warm brown eyes,
warm medium skin tone, natural makeup,
navy blue blazer, professional setting
"""

library = create_character_library(emma_base, "emma", seed=42)
```

---

## Method 3: Prompt Engineering for Consistency

### Key Principles

**1. Be Extremely Specific**
```python
# ❌ Vague (will vary between generations)
prompt = "pretty woman with dark hair"

# ✅ Specific (more consistent)
prompt = """
Professional portrait of Sarah Martinez, 32-year-old woman,
long straight dark brown hair (#2C1810 color), center-parted,
dark brown eyes, light olive skin (Fitzpatrick type III),
natural makeup with defined eyebrows and nude lipstick,
wearing charcoal gray blazer, white background,
soft studio lighting from 45-degree angle,
neutral expression, direct eye contact with camera,
photorealistic, professional photography
"""
```

**2. Use Named Characters**
```python
# ✅ Better - gives model a consistent identity anchor
prompt = "Emma Chen, professional tech entrepreneur, ..."
```

**3. Include Color Codes**
```python
# ✅ Precise colors ensure consistency
prompt = """
Hair: dark brown (#2C1810)
Eyes: warm brown (#4A2F1B)
Skin: warm medium tone (Fitzpatrick III-IV)
Clothing: navy blue blazer (#1B2845)
"""
```

**4. Specify Technical Details**
```python
# ✅ Photography details help consistency
prompt = """
Professional headshot photography,
50mm lens, f/2.8 aperture,
soft box lighting at 45 degrees,
neutral gray background (#B8B8B8),
studio conditions
"""
```

---

## Complete Character Management System

```python
import requests
import base64
import json
from pathlib import Path
from datetime import datetime

class AIInfluencerManager:
    """Complete system for managing AI influencer character consistency"""
    
    def __init__(self, api_key, character_name):
        self.api_url = "https://romantony--z-image-turbo-fastapi-app.modal.run/generate"
        self.api_key = api_key
        self.character_name = character_name
        self.character_dir = Path(f"characters/{character_name}")
        self.character_dir.mkdir(parents=True, exist_ok=True)
    
    def create_character(self, profile, seed=None):
        """Create initial character with profile"""
        
        if seed is None:
            seed = 42  # Default consistent seed
        
        payload = {
            "prompt": profile,
            "seed": seed,
            "width": 1024,
            "height": 1024,
            "num_inference_steps": 9,
            "guidance_scale": 3.5
        }
        
        headers = {"X-API-Key": self.api_key}
        response = requests.post(self.api_url, json=payload, headers=headers)
        
        if response.status_code == 200:
            result = response.json()
            
            # Save master image
            master_file = self.character_dir / "master.png"
            image_bytes = base64.b64decode(result["image"])
            with open(master_file, "wb") as f:
                f.write(image_bytes)
            
            # Save character profile
            profile_data = {
                "name": self.character_name,
                "profile": profile,
                "seed": result.get("seed"),
                "created": datetime.now().isoformat(),
                "master_image": str(master_file)
            }
            
            profile_file = self.character_dir / "profile.json"
            with open(profile_file, "w") as f:
                json.dump(profile_data, f, indent=2)
            
            print(f"✅ Character created: {self.character_name}")
            print(f"   Master: {master_file}")
            print(f"   Seed: {result.get('seed')}")
            
            return profile_data
        else:
            print(f"❌ Error: {response.status_code}")
            return None
    
    def generate_variation(self, context, variation_name):
        """Generate character variation for specific context"""
        
        # Load character profile
        profile_file = self.character_dir / "profile.json"
        with open(profile_file, "r") as f:
            profile_data = json.load(f)
        
        # Create variation prompt
        base_prompt = profile_data["profile"]
        full_prompt = f"{base_prompt}, {context}"
        
        payload = {
            "prompt": full_prompt,
            "seed": profile_data["seed"],  # Use same seed
            "width": 1024,
            "height": 1024
        }
        
        headers = {"X-API-Key": self.api_key}
        response = requests.post(self.api_url, json=payload, headers=headers)
        
        if response.status_code == 200:
            result = response.json()
            
            # Save variation
            var_file = self.character_dir / f"{variation_name}.png"
            image_bytes = base64.b64decode(result["image"])
            with open(var_file, "wb") as f:
                f.write(image_bytes)
            
            print(f"✅ Variation created: {variation_name}")
            return str(var_file)
        else:
            print(f"❌ Error: {response.status_code}")
            return None
    
    def get_master_image(self):
        """Get path to master character image"""
        return str(self.character_dir / "master.png")
    
    def regenerate_from_seed(self):
        """Regenerate master image using saved seed"""
        profile_file = self.character_dir / "profile.json"
        with open(profile_file, "r") as f:
            profile_data = json.load(f)
        
        return self.create_character(
            profile_data["profile"],
            seed=profile_data["seed"]
        )

# Example usage
manager = AIInfluencerManager(
    api_key="vIQUy-yLtjd9ZL5m-2x9695LnaJHb2Rv-7J3jR8XdMo",
    character_name="emma_chen"
)

# Create character
emma_profile = """
Professional portrait of Emma Chen, 28-year-old Asian-American tech entrepreneur,
shoulder-length black hair (#1C1C1C) with subtle brown highlights, side-parted,
warm brown eyes (#4A2F1B), warm medium skin tone (Fitzpatrick type III),
natural makeup with defined eyebrows, soft pink lipstick,
confident friendly expression with slight smile,
wearing navy blue blazer (#1B2845) over white blouse,
small silver stud earrings, no other jewelry,
neutral gray background (#B8B8B8),
soft studio lighting from 45-degree angle, key light with fill,
looking directly at camera, eye-level perspective,
professional headshot photography, 50mm lens, f/2.8,
photorealistic, high detail, 8k quality
"""

# Initialize character
manager.create_character(emma_profile)

# Generate variations for different contexts
manager.generate_variation(
    "presenting to camera, engaging expression, professional demeanor",
    "presenting"
)

manager.generate_variation(
    "thoughtful expression, looking slightly off-camera, contemplative",
    "thoughtful"
)

manager.generate_variation(
    "warm smile, friendly and approachable, welcoming expression",
    "friendly"
)

# Get master image for video generation
master_img = manager.get_master_image()
print(f"\nMaster image for video: {master_img}")
```

---

## Best Practices Checklist

### ✅ Character Creation
- [ ] Use fixed seed (e.g., 42) for reproducibility
- [ ] Include specific physical features (hair color code, eye color, skin tone)
- [ ] Name your character (e.g., "Emma Chen")
- [ ] Specify age, ethnicity, and unique identifiers
- [ ] Document exact prompt and seed in metadata file
- [ ] Generate at 1024x1024 resolution minimum
- [ ] Save master reference image

### ✅ Prompt Engineering
- [ ] Use consistent character name in all prompts
- [ ] Keep core features identical across variations
- [ ] Only modify context/expression, not physical features
- [ ] Include specific color codes (hex values)
- [ ] Specify lighting conditions consistently
- [ ] Use professional photography terminology

### ✅ File Management
- [ ] Organize by character name (folders)
- [ ] Keep metadata JSON with seed and prompt
- [ ] Version control reference images
- [ ] Create variation library for different angles
- [ ] Document which image used for each video

### ✅ Quality Control
- [ ] Test regeneration with same seed
- [ ] Compare features across variations
- [ ] Maintain consistent resolution
- [ ] Use same guidance_scale value
- [ ] Review before video generation

---

## Integration with Video Generation

### Workflow: Image → Video Pipeline

```python
def complete_content_pipeline(character_name, script_audio_path, video_context):
    """
    Complete pipeline from character creation to video generation
    
    Args:
        character_name: Name of AI influencer
        script_audio_path: Path to audio file
        video_context: Description for video generation
    """
    
    # Step 1: Get character master image
    manager = AIInfluencerManager(API_KEY, character_name)
    master_image = manager.get_master_image()
    
    # Step 2: Generate video using Wan2.2 API
    wan2_url = "https://romantony--wan2-s2v-fastapi-app.modal.run/generate-video"
    
    files = {
        'image': open(master_image, 'rb'),
        'audio': open(script_audio_path, 'rb')
    }
    
    data = {
        'prompt': f"{character_name} {video_context}",
        'resolution': '720p'
    }
    
    headers = {'X-API-Key': API_KEY}
    response = requests.post(wan2_url, files=files, data=data, headers=headers)
    
    if response.status_code == 200:
        result = response.json()
        video_bytes = base64.b64decode(result['video'])
        
        # Save video
        output_file = f"{character_name}_video_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
        with open(output_file, 'wb') as f:
            f.write(video_bytes)
        
        print(f"✅ Complete! Video saved: {output_file}")
        return output_file
    else:
        print(f"❌ Video generation failed: {response.status_code}")
        return None

# Example: Create complete content
complete_content_pipeline(
    character_name="emma_chen",
    script_audio_path="intro_script.wav",
    video_context="introducing herself warmly, professional and friendly"
)
```

---

## Response Format

### Success (200)
```json
{
  "image": "base64_encoded_image_data...",
  "seed": 42,
  "width": 1024,
  "height": 1024
}
```

### Error (401)
```json
{
  "detail": "Invalid or missing API key. Include 'X-API-Key' header."
}
```

### Error (422)
```json
{
  "detail": [
    {
      "loc": ["body", "prompt"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

---

## Cost & Performance

| Resolution | Steps | GPU Time | Cost per Image |
|------------|-------|----------|----------------|
| 1024x1024 | 9 | ~2s | ~$0.002 |
| 1024x1024 | 25 | ~5s | ~$0.006 |
| 2048x2048 | 9 | ~8s | ~$0.009 |

**GPU:** A100-80GB @ $4.00/hour

---

## Troubleshooting

**Issue:** Different character in each generation
- **Solution:** Use fixed seed and exact same prompt

**Issue:** Features vary slightly
- **Solution:** Be more specific (add color codes, measurements)

**Issue:** Seed doesn't work perfectly
- **Solution:** Seeds provide consistency but not 100% identical results; create master reference and reuse the actual image file

**Issue:** Can't reproduce master image
- **Solution:** Save metadata JSON with exact prompt and seed used

---

## Quick Start Script

```python
# save as: create_influencer.py
import requests
import base64
import json

API_URL = "https://romantony--z-image-turbo-fastapi-app.modal.run/generate"
API_KEY = "vIQUy-yLtjd9ZL5m-2x9695LnaJHb2Rv-7J3jR8XdMo"

# Define your character
CHARACTER_PROFILE = """
[Replace with your detailed character description]
"""

# Generate master character
payload = {
    "prompt": CHARACTER_PROFILE,
    "seed": 42,
    "width": 1024,
    "height": 1024
}

response = requests.post(
    API_URL,
    json=payload,
    headers={"X-API-Key": API_KEY}
)

if response.status_code == 200:
    result = response.json()
    
    # Save image
    image_bytes = base64.b64decode(result["image"])
    with open("master_character.png", "wb") as f:
        f.write(image_bytes)
    
    # Save metadata
    with open("master_character.json", "w") as f:
        json.dump({
            "prompt": CHARACTER_PROFILE,
            "seed": result["seed"]
        }, f, indent=2)
    
    print("✅ Master character created!")
    print(f"   Image: master_character.png")
    print(f"   Seed: {result['seed']}")
else:
    print(f"❌ Error: {response.status_code}")
```

Run with: `python create_influencer.py`

---

## Support

- **Repository:** https://github.com/romantony/storystudio-zimage
- **Video API:** See storystudio-wan2 repository
- **Issues:** File on GitHub

For character consistency issues, always include:
1. Original prompt used
2. Seed value
3. Sample images showing inconsistency
