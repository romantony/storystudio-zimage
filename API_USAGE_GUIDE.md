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
For AI influencers or video series, maintaining the same character appearance across all content is crucial for brand recognition and audience connection. This guide provides proven workflows for keeping your character consistent across scenes.

---

## The Character Blueprint Method (Recommended)

### Step 1: Create Your Character Core Blueprint

Before generating any images, define a **locked character specification** that you'll reuse everywhere.

**Your blueprint must include:**
- Age (e.g., *25-year-old*)
- Gender
- Skin tone (specific shade)
- Face shape (oval, heart-shaped, etc.)
- Eyes (shape, color)
- Nose/lips (full/thin, etc.)
- Hair (length, color, style, parting)
- Body type (slim-athletic, curvy, etc.)
- Signature details (freckles, mole, tattoo, jewelry)
- Usual vibe (confident, calm, playful, etc.)

**Example Character Blueprint:**
```
a hyper-realistic 25-year-old female influencer with warm light-brown skin, 
oval face, sharp defined jawline, almond-shaped dark brown eyes, 
long straight black hair with a center part, naturally full eyebrows, 
subtle nude makeup, soft glossy lips, slim-athletic build, 
confident but friendly expression
```

💡 **Critical Rule:** This character core block is **copy-pasted into every prompt**. You only change the **scene, outfit, pose, and environment**.

---

### Step 2: Generate Master Reference Image

```python
class CharacterCreator:
    def __init__(self, api_key):
        self.api_url = "https://romantony--z-image-turbo-fastapi-app.modal.run/generate"
        self.api_key = api_key
    
    def create_master_reference(self, character_core, character_name):
        """
        Create the master reference image with neutral pose and clean background
        
        Args:
            character_core: Your locked character blueprint
            character_name: Name for file saving
        """
        
        # Build master reference prompt: Character Core + Neutral Setup
        master_prompt = f"""
        {character_core},
        neutral pose, clean white background, 
        professional studio lighting, face clearly visible,
        medium shot, 50mm lens, shallow depth of field,
        photorealistic portrait photography, 4K ultra detailed
        """
        
        payload = {
            "prompt": master_prompt,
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
            
            master_file = f"{character_name}_master.png"
            with open(master_file, "wb") as f:
                f.write(image_bytes)
---

### Step 3: Prompt Structure for Scene Consistency

Use this proven prompt pattern for **every scene**:

```
[Character Core] + [Current Outfit] + [Pose & Camera] + [Environment/Scene] + [Style/Quality]
```

**Example: Skiing Scene**
```python
prompt = f"""
{emma_core},
wearing stylish white and teal ski jacket and pants with a beanie and gloves,
standing on a snowy mountain slope holding ski poles,
distant pine trees and mountains in the background, cold breath visible in the air,
cinematic soft daylight, 4K ultra detailed, travel influencer aesthetic,
shallow depth of field
"""
```

**Example: Boardroom Scene**
```python
prompt = f"""
{emma_core},
wearing a tailored dark blazer and minimal jewelry,
seated at a modern conference table with a laptop open,
glass walls with city skyline behind her, soft office lighting,
4K ultra detailed, business influencer aesthetic,
crisp focus with slightly blurred background
"""
```

**Notice:** The **face and body description stays identical**—only the **outfit, environment, and context** change.

---

### Step 4: Generate Scene Variations

```python
def generate_scene_variation(character_core, scene_description, character_name, scene_name):
    """
    Generate a new scene while maintaining character consistency
```python
class SceneLibrary:
    """Pre-built scene templates for consistent character generation"""
    
    def __init__(self, character_core):
        self.character_core = character_core
        
        # Scene library: just plug-and-play
        self.scenes = {
            "yacht_champagne": """
                wearing a flowing white sundress and oversized sunglasses,
                lounging on the sun deck of a sleek white luxury yacht, 
                holding a glass of sparkling champagne,
                calm blue ocean and distant horizon in the background,
                late afternoon golden sunlight, subtle lens flare,
                4K ultra detailed, luxury lifestyle Instagram influencer aesthetic,
                shallow depth of field
            """,
            
            "skiing": """
                wearing stylish white and teal ski jacket and pants with gloves and a beanie,
                standing on a snowy mountain slope holding ski poles,
                fresh powder and distant pine trees behind her,
                cold breath visible in the air, cinematic daylight,
                travel influencer aesthetic
            """,
            
            "snorkeling": """
                wearing a bright aqua rash guard and swimwear with a snorkeling mask,
                partially underwater in a clear tropical ocean,
                coral reef and fish visible, sunlight rays cutting through the water,
                GoPro-style shot, vibrant colors, adventure vlogger aesthetic
            """,
            
            "coffee_shop": """
                wearing a cozy cream sweater and minimal jewelry,
                sitting at a rustic coffee shop table with a latte art cappuccino,
                warm ambient lighting with soft bokeh from string lights,
                natural window light, casual lifestyle influencer aesthetic,
                4K ultra detailed, shallow depth of field
            """,
            
            "gym_workout": """
                wearing sleek black athletic wear and wireless earbuds,
                performing a workout pose in a modern gym,
                dumbbells and equipment slightly blurred in background,
                energetic morning light, fitness influencer aesthetic,
                4K ultra detailed, dynamic composition
            """,
            
            "boardroom": """
                wearing a tailored dark blazer and minimal jewelry,
                seated at a modern glass conference table with a laptop open,
                glass walls with city skyline behind her, soft office lighting,
                4K ultra detailed, business influencer aesthetic,
                crisp focus with slightly blurred background
            """,
            
            "beach_sunset": """
                wearing a breezy linen outfit and sun hat,
                walking barefoot on a pristine beach at golden hour,
                waves gently lapping the shore, warm sunset glow,
                tropical palm trees silhouetted in background,
                travel lifestyle influencer aesthetic, cinematic lighting
            """
        }
    
    def generate_scene(self, scene_name, api_key):
        """Generate a scene from the library"""
        if scene_name not in self.scenes:
            print(f"❌ Scene '{scene_name}' not found")
            return None
        
        # Combine character core + scene
        full_prompt = f"{self.character_core}, {self.scenes[scene_name]}"
        
        payload = {
            "prompt": full_prompt,
            "seed": 42,  # Fixed seed for consistency
            "width": 1024,
            "height": 1024
        }
        
        headers = {"X-API-Key": api_key}
        response = requests.post(API_URL, json=payload, headers=headers)
---

## Avoiding Common Pitfalls

### Issue 1: Face Changes Slightly Between Scenes
**Causes:**
Keep your influencer feeling like the same "persona" across scenes:

**1. Use Similar Focal Lengths**
```python
# Consistent camera feel
style_template = """
medium shot, 50mm lens, shallow depth of field,
4K ultra detailed, hyper-realistic, Instagram influencer aesthetic
"""

# Apply to all scenes
prompt = f"{character_core}, {scene_details}, {style_template}"
```

**2. Maintain Lighting Consistency**
```python
# Pick one lighting style and stick with it
lighting_styles = {
    "natural": "soft natural daylight, gentle shadows",
    "golden_hour": "warm golden-hour lighting, cinematic glow",
    "studio": "professional studio lighting, soft box at 45 degrees",
    "lifestyle": "ambient lifestyle lighting, natural window light"
}

# Use same lighting style across related scenes
lighting = lighting_styles["natural"]
prompt = f"{character_core}, {scene_details}, {lighting}"
```

**3. Consistent Style Tags**
```python
# Define your influencer's visual brand
brand_style = "4K ultra detailed, hyper-realistic, luxury lifestyle aesthetic, shallow depth of field"

# Add to every prompt
def build_consistent_prompt(character_core, scene, brand_style):
    return f"{character_core}, {scene}, {brand_style}"
```

### Seed Strategy for Batching

```python
def generate_batch_and_select(character_core, scene_description, num_variants=4):
    """
    Generate multiple variants and manually select the best match
    
    Strategy:
    - Same seed = similar facial structure, different compositions
    - Different seeds = more variety while maintaining character core
    """
    
    variants = []
    base_seed = 42
    
    for i in range(num_variants):
        # Slightly vary seed for diversity
        seed = base_seed + i
        
        prompt = f"{character_core}, {scene_description}"
        
        payload = {
            "prompt": prompt,
            "seed": seed,
            "width": 1024,
            "height": 1024
        }
        
        headers = {"X-API-Key": API_KEY}
        response = requests.post(API_URL, json=payload, headers=headers)
        
        if response.status_code == 200:
            result = response.json()
            image_bytes = base64.b64decode(result["image"])
            
            filename = f"variant_{i+1}_seed{seed}.png"
            with open(filename, "wb") as f:
                f.write(image_bytes)
            
            variants.append({
                "file": filename,
                "seed": seed
            })
            
            print(f"✅ Generated variant {i+1}: {filename}")
    
    print(f"\n📋 Review {len(variants)} variants and select the best face match")
    return variants

# Example usage
emma_core = "a hyper-realistic 28-year-old female influencer..."
yacht_scene = "lounging on luxury yacht with champagne..."

# Generate 4 variants
variants = generate_batch_and_select(emma_core, yacht_scene, num_variants=4)

# Manually review and select best one
# Then use that seed for similar scenes
```ule:** Never remove core traits, never add conflicting traits

```python
class CharacterConsistencyChecker:
    """Validate prompts maintain character consistency"""
    
    def __init__(self, character_core):
        self.character_core = character_core
        # Extract key features
        self.required_features = self._extract_features(character_core)
    
    def _extract_features(self, core):
        """Extract key physical features from character core"""
        return {
            'skin_tone': 'warm light-brown skin',
            'face': 'oval face',
            'eyes': 'almond-shaped dark brown eyes',
            'hair': 'long straight black hair with a center part',
            'build': 'slim-athletic build'
        }
    
    def validate_prompt(self, prompt):
        """Check if prompt maintains character consistency"""
        issues = []
        
        for feature_name, feature_desc in self.required_features.items():
            if feature_desc.lower() not in prompt.lower():
                issues.append(f"⚠️  Missing: {feature_name} ({feature_desc})")
        
        if issues:
            print("❌ Character consistency issues:")
            for issue in issues:
                print(f"   {issue}")
            return False
        else:
            print("✅ Character prompt is consistent")
            return True

# Example usage
emma_core = "a hyper-realistic 28-year-old female influencer with warm light-brown skin..."
checker = CharacterConsistencyChecker(emma_core)

# Validate before generation
scene_prompt = f"{emma_core}, wearing ski jacket at mountain resort"
if checker.validate_prompt(scene_prompt):
    # Generate image
    pass
```

---

## Method 3: Advanced Consistency Techniques

### Camera, Angle, and Style Consistency
            output_file = f"character_{scene_name}.png"
            with open(output_file, "wb") as f:
                f.write(image_bytes)
            
            print(f"✅ Generated scene: {output_file}")
            return output_file
        else:
            print(f"❌ Error: {response.status_code}")
            return None
    
    def generate_all_scenes(self, api_key, character_name):
        """Generate all scenes in the library"""
        results = {}
        for scene_name in self.scenes.keys():
            print(f"\nGenerating: {scene_name}...")
            file_path = self.generate_scene(scene_name, api_key)
            if file_path:
                results[scene_name] = file_path
        return results

# Example usage
emma_core = """
a hyper-realistic 28-year-old female influencer with warm light-brown skin,
oval face, sharp defined jawline, almond-shaped dark brown eyes,
long straight black hair with a center part, naturally full eyebrows,
subtle nude makeup, soft glossy lips, slim-athletic build,
confident but friendly expression
"""

# Initialize scene library
library = SceneLibrary(emma_core)

# Generate specific scene
library.generate_scene("yacht_champagne", API_KEY)

# Or generate all scenes
all_scenes = library.generate_all_scenes(API_KEY, "emma")
```         }
            
            with open(f"{character_name}_character_data.json", 'w') as f:
                json.dump(metadata, f, indent=2)
            
            return master_file, result.get("seed")
        else:
            print(f"❌ Error: {response.status_code}")
            return None, None

# Example: Create your AI influencer master reference
creator = CharacterCreator("vIQUy-yLtjd9ZL5m-2x9695LnaJHb2Rv-7J3jR8XdMo")

# Character Core Blueprint (LOCKED - never changes)
emma_core = """
a hyper-realistic 28-year-old female influencer with warm light-brown skin,
oval face, sharp defined jawline, almond-shaped dark brown eyes,
long straight black hair with a center part, naturally full eyebrows,
subtle nude makeup, soft glossy lips, slim-athletic build,
confident but friendly expression
"""

# Create master reference
master_file, seed = creator.create_master_reference(emma_core, "emma")
```

---

## Method 2: Character Variation Library

Create multiple consistent angles/expressions of the same character:
### ✅ Before Generation: Character Setup
- [ ] Create locked character core blueprint with ALL physical details
- [ ] Include: age, skin tone, face shape, eyes, hair (with parting), body type
- [ ] Add signature details (freckles, mole, jewelry, etc.)
- [ ] Generate neutral master reference image
- [ ] Save character core text in a separate file/variable
- [ ] Fix seed value (e.g., 42) for reproducibility
- [ ] Save master reference at 1024x1024 minimum
- [ ] Create metadata JSON with character core + seed

### ✅ Before Each Scene: Consistency Check
- [ ] Character core block is copy-pasted into prompt (not modified)
- [ ] Core features are 100% identical to master reference
- [ ] Only changing: outfit, pose, environment, not physical features
- [ ] Using same seed as master reference
- [ ] Style/lighting terms consistent with other scenes
- [ ] No conflicting traits added (e.g., different hair length)

### ✅ Prompt Structure
- [ ] Format: [Character Core] + [Outfit] + [Pose] + [Environment] + [Style]
- [ ] Character core NEVER changes between scenes
- [ ] Hair description never removed from prompt
- [ ] Skin tone specification stays identical
- [ ] Named character for identity anchor (e.g., "Emma Chen")
- [ ] Consistent photography style (50mm lens, shallow DOF, etc.)

### ✅ After Generation: Quality Control
- [ ] Compare face to master reference (shape, eyes, hair, skin)
- [ ] Check hair parting/length matches character core
- [ ] Verify skin tone hasn't shifted
- [ ] Confirm no feature drift occurred
- [ ] If drift detected, increase emphasis on key traits in prompt
- [ ] Generate batch of 4-8, pick best face match

### ✅ File Management
- [ ] Organize by character name folders
- [ ] Keep character_data.json with locked character core
- [ ] Save scene images with descriptive names (emma_yacht.png)
- [ ] Document which master reference used for videos
- [ ] Version control if character updated (v1, v2)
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

**Issue:** Face keeps changing slightly in each scene
- **Cause:** Character core not included in every prompt, or core features being modified
- **Solution:** Copy-paste the EXACT character core block into every prompt. Never modify physical features.
- **Fix:** Re-emphasize key traits: "long straight black hair with a center part", "warm light-brown skin"

**Issue:** Different skin tones across scenes
- **Cause:** Omitting skin tone from prompt, or strong color filters altering appearance
- **Solution:** Always specify same skin tone in character core. Lock it with Fitzpatrick scale.
- **Fix:** "warm light-brown skin (Fitzpatrick type III)" in EVERY prompt

**Issue:** Hair changing length or style
- **Cause:** Removing hair description or using vague terms
- **Solution:** Never remove hair from character core. Be specific: "long straight black hair with a center part"
- **Fix:** If you need different hairstyle, treat as character v2 and keep that consistent separately

**Issue:** Features drift over multiple generations
- **Cause:** Prompt drift - gradually changing or removing details over time
- **Solution:** Use character core as a locked template. Never remove core traits, never add conflicting traits.
- **Fix:** Implement CharacterConsistencyChecker to validate prompts before generation

**Issue:** Seed doesn't give perfect consistency
- **Cause:** Seeds help but aren't 100% deterministic across different scenes
- **Solution:** Combine fixed seed + locked character core + batch generation strategy
- **Fix:** Generate 4-8 variants, manually select best face match for each scene

---

## Team Workflow Checklist

Before finalizing any scene, ask these questions:

**1. Character Core Check**
- [ ] Is the character core description present in the prompt?
- [ ] Are ALL physical features from the master reference included?
- [ ] Did I copy-paste the character core or retype it? (Always copy-paste!)

**2. Master Reference Check**
- [ ] Does the face match the master reference image?
- [ ] Face shape, eyes, and hair parting match?
- [ ] Skin tone consistent?

**3. Consistency Check**
- [ ] Am I using the same seed as the master reference?
- [ ] Are style/lighting terms consistent with other scenes?
- [ ] Did I only change outfit/environment, not physical features?

**4. Drift Prevention**
- [ ] No features removed from character core?
- [ ] No conflicting traits added?
- [ ] Hair description still complete and specific?

✅ **If all checks pass:** Your influencer will look like **one person living many moments**, not multiple similar-looking people.

---

## Production Workflow Summary

```python
# 1. Define character core (ONCE, never change)
character_core = """
a hyper-realistic 25-year-old female influencer with warm light-brown skin,
oval face, sharp defined jawline, almond-shaped dark brown eyes,
long straight black hair with a center part, naturally full eyebrows,
subtle nude makeup, soft glossy lips, slim-athletic build,
confident but friendly expression
"""

# 2. Generate master reference (neutral pose, clean background)
master_prompt = f"{character_core}, neutral pose, clean background, studio lighting"
# Save as: character_master.png

# 3. Create scene library
scenes = {
    "yacht": "lounging on luxury yacht with champagne...",
    "skiing": "wearing ski gear on snowy mountain...",
    "boardroom": "in business attire at conference table..."
}

# 4. Generate each scene (character_core stays locked)
for scene_name, scene_details in scenes.items():
    full_prompt = f"{character_core}, {scene_details}"
    # Generate with same seed (42)
    # Save as: character_{scene_name}.png

# 5. Quality control
# Compare each scene to master reference
# Check: face shape, eyes, hair parting, skin tone

# 6. Use master reference for video generation
# Feed character_master.png to Wan2.2 API with audio
```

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
