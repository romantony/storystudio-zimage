"""
Example usage scripts for Z-Image Modal deployment
"""

import modal


def example_basic():
    """Basic image generation example"""
    print("Example 1: Basic Image Generation")
    print("-" * 50)
    
    ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")
    
    with ZImageModel() as model:
        image_bytes = model.generate.remote(
            prompt="A beautiful sunset over the ocean",
            seed=42,
        )
        
        with open("example_basic.png", "wb") as f:
            f.write(image_bytes)
        
        print("✓ Image saved to example_basic.png\n")


def example_photorealistic():
    """Photorealistic image generation"""
    print("Example 2: Photorealistic Image")
    print("-" * 50)
    
    ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")
    
    prompt = """
    Professional portrait photograph of a young woman with long flowing hair,
    natural lighting, shallow depth of field, bokeh background,
    warm color tones, detailed skin texture, expressive eyes
    """
    
    with ZImageModel() as model:
        image_bytes = model.generate.remote(
            prompt=prompt.strip(),
            height=1024,
            width=768,  # Portrait orientation
            seed=123,
        )
        
        with open("example_photorealistic.png", "wb") as f:
            f.write(image_bytes)
        
        print("✓ Image saved to example_photorealistic.png\n")


def example_bilingual_text():
    """Bilingual text rendering example"""
    print("Example 3: Bilingual Text Rendering")
    print("-" * 50)
    
    ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")
    
    prompt = """
    A colorful storefront sign with the text "欢迎 WELCOME" in large bold letters,
    Chinese characters on top and English below, vintage design,
    hanging on a red brick wall, bright daytime lighting
    """
    
    with ZImageModel() as model:
        image_bytes = model.generate.remote(
            prompt=prompt.strip(),
            seed=456,
        )
        
        with open("example_bilingual.png", "wb") as f:
            f.write(image_bytes)
        
        print("✓ Image saved to example_bilingual.png\n")


def example_traditional_chinese():
    """Traditional Chinese cultural scene"""
    print("Example 4: Traditional Chinese Scene")
    print("-" * 50)
    
    ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")
    
    prompt = """
    Young Chinese woman in red Hanfu, intricate embroidery.
    Impeccable makeup, red floral forehead pattern.
    Elaborate high bun, golden phoenix headdress, red flowers, beads.
    Holds round folding fan with lady, trees, bird.
    Soft-lit outdoor night background, silhouetted tiered pagoda,
    blurred colorful distant lights.
    """
    
    with ZImageModel() as model:
        image_bytes = model.generate.remote(
            prompt=prompt.strip(),
            seed=42,
        )
        
        with open("example_chinese_traditional.png", "wb") as f:
            f.write(image_bytes)
        
        print("✓ Image saved to example_chinese_traditional.png\n")


def example_batch_variations():
    """Generate multiple variations of the same concept"""
    print("Example 5: Batch Variations")
    print("-" * 50)
    
    ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")
    
    # Same base concept with different details
    prompts = [
        "A serene Japanese garden with cherry blossoms in spring, morning light",
        "A serene Japanese garden with maple trees in autumn, golden hour",
        "A serene Japanese garden with snow-covered stones in winter, soft lighting",
        "A serene Japanese garden with green bamboo in summer, noon light",
    ]
    
    with ZImageModel() as model:
        images = model.generate_batch.remote(
            prompts=prompts,
            seeds=[100, 200, 300, 400],
        )
        
        for idx, image_bytes in enumerate(images):
            with open(f"example_variation_{idx}.png", "wb") as f:
                f.write(image_bytes)
            print(f"✓ Variation {idx} saved")
    
    print()


def example_different_styles():
    """Generate images in different artistic styles"""
    print("Example 6: Different Artistic Styles")
    print("-" * 50)
    
    ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")
    
    base_subject = "a majestic lion"
    
    prompts = [
        f"{base_subject}, photorealistic, wildlife photography",
        f"{base_subject}, oil painting, impressionist style",
        f"{base_subject}, digital art, cyberpunk aesthetic, neon colors",
        f"{base_subject}, watercolor painting, soft pastel colors",
        f"{base_subject}, pencil sketch, detailed line art",
    ]
    
    with ZImageModel() as model:
        images = model.generate_batch.remote(
            prompts=prompts,
            seeds=[501, 502, 503, 504, 505],
        )
        
        styles = ["photo", "oil", "cyber", "watercolor", "sketch"]
        for idx, (image_bytes, style) in enumerate(zip(images, styles)):
            with open(f"example_style_{style}.png", "wb") as f:
                f.write(image_bytes)
            print(f"✓ {style.capitalize()} style saved")
    
    print()


def example_architecture():
    """Architectural and interior design examples"""
    print("Example 7: Architecture & Interior Design")
    print("-" * 50)
    
    ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")
    
    prompts = [
        "Modern minimalist living room, floor-to-ceiling windows, natural light, Scandinavian design",
        "Victorian-era mansion exterior, intricate stonework, grand entrance, autumn setting",
        "Futuristic skyscraper with organic curves, glass and steel, sunset reflection",
    ]
    
    with ZImageModel() as model:
        images = model.generate_batch.remote(
            prompts=prompts,
            seeds=[601, 602, 603],
        )
        
        names = ["interior", "victorian", "futuristic"]
        for image_bytes, name in zip(images, names):
            with open(f"example_arch_{name}.png", "wb") as f:
                f.write(image_bytes)
            print(f"✓ {name.capitalize()} saved")
    
    print()


def example_fantasy_scifi():
    """Fantasy and sci-fi themed images"""
    print("Example 8: Fantasy & Sci-Fi")
    print("-" * 50)
    
    ZImageModel = modal.Cls.lookup("z-image-turbo", "ZImageModel")
    
    prompts = [
        "Ancient dragon perched on a mountain peak, breathing fire into the sky, epic fantasy",
        "Alien planet landscape with twin suns, purple vegetation, exotic rock formations",
        "Steampunk airship floating above Victorian London, brass gears, steam clouds",
    ]
    
    with ZImageModel() as model:
        images = model.generate_batch.remote(
            prompts=prompts,
            seeds=[701, 702, 703],
        )
        
        names = ["dragon", "alien_planet", "steampunk"]
        for image_bytes, name in zip(images, names):
            with open(f"example_fantasy_{name}.png", "wb") as f:
                f.write(image_bytes)
            print(f"✓ {name.replace('_', ' ').capitalize()} saved")
    
    print()


if __name__ == "__main__":
    print("=" * 50)
    print("Z-Image Usage Examples")
    print("=" * 50)
    print()
    
    # Run all examples
    examples = [
        example_basic,
        example_photorealistic,
        example_bilingual_text,
        example_traditional_chinese,
        example_batch_variations,
        example_different_styles,
        example_architecture,
        example_fantasy_scifi,
    ]
    
    for example_func in examples:
        try:
            example_func()
        except Exception as e:
            print(f"✗ Error in {example_func.__name__}: {e}\n")
    
    print("=" * 50)
    print("Examples completed!")
    print("=" * 50)
