#!/usr/bin/env python3
"""
Text-to-Image Generation using Azure OpenAI Service (DALL-E)
Updated for May 2026 - Modern OpenAI SDK 1.x

This version uses the modern OpenAI SDK with Azure support
Compatible with DALL-E 2 and DALL-E 3
"""

import os
import sys
import argparse
from openai import AzureOpenAI
from PIL import Image
import requests
from io import BytesIO
from typing import Optional, List


class AzureOpenAIImageGenerator:
    """
    Azure OpenAI Service for DALL-E image generation
    Updated for modern OpenAI SDK 1.x (May 2026)
    """
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        endpoint: Optional[str] = None,
        api_version: Optional[str] = None,
        deployment_name: Optional[str] = None
    ):
        """
        Initialize Azure OpenAI client (modern SDK)
        
        Args:
            api_key: Azure OpenAI API key (or use AZURE_OPENAI_API_KEY env var)
            endpoint: Azure OpenAI endpoint (or use AZURE_OPENAI_ENDPOINT env var)
            api_version: API version (default: 2024-02-01, or use AZURE_OPENAI_API_VERSION)
            deployment_name: Deployment name (or use AZURE_OPENAI_DEPLOYMENT_NAME env var)
        """
        self.api_key = api_key or os.environ.get("AZURE_OPENAI_API_KEY")
        self.endpoint = endpoint or os.environ.get("AZURE_OPENAI_ENDPOINT")
        self.api_version = api_version or os.environ.get("AZURE_OPENAI_API_VERSION", "2024-02-01")
        self.deployment_name = deployment_name or os.environ.get("AZURE_OPENAI_DEPLOYMENT_NAME", "dall-e-3")
        
        if not self.api_key:
            raise ValueError(
                "Azure OpenAI API key required!\n"
                "Set AZURE_OPENAI_API_KEY environment variable or pass api_key parameter."
            )
        
        if not self.endpoint:
            raise ValueError(
                "Azure OpenAI endpoint required!\n"
                "Set AZURE_OPENAI_ENDPOINT environment variable or pass endpoint parameter.\n"
                "Format: https://your-resource.openai.azure.com/"
            )
        
        # Initialize modern Azure OpenAI client
        self.client = AzureOpenAI(
            api_key=self.api_key,
            api_version=self.api_version,
            azure_endpoint=self.endpoint
        )
        
        print(f"✓ Azure OpenAI Service initialized (modern SDK)")
        print(f"  Endpoint: {self.endpoint}")
        print(f"  API Version: {self.api_version}")
        print(f"  Deployment: {self.deployment_name}")
    
    def generate_image(
        self,
        prompt: str,
        size: str = "1024x1024",
        quality: str = "standard",
        style: str = "vivid",
        n: int = 1
    ) -> List[Image.Image]:
        """
        Generate image(s) using Azure OpenAI DALL-E
        
        Args:
            prompt: Text description of desired image
            size: Image size ("1024x1024", "1792x1024", "1024x1792" for DALL-E 3)
                  or ("256x256", "512x512", "1024x1024" for DALL-E 2)
            quality: "standard" or "hd" (DALL-E 3 only)
            style: "vivid" or "natural" (DALL-E 3 only)
            n: Number of images (1-10 for DALL-E 2, only 1 for DALL-E 3)
        
        Returns:
            List of PIL Image objects
        """
        print(f"\n🎨 Generating with Azure OpenAI ({self.deployment_name})...")
        print(f"📝 Prompt: {prompt}")
        print(f"📐 Size: {size}")
        print(f"⚙️  Quality: {quality}, Style: {style}")
        print(f"🖼️  Count: {n}")
        
        try:
            # Use modern SDK
            response = self.client.images.generate(
                model=self.deployment_name,
                prompt=prompt,
                size=size,
                quality=quality,
                style=style,
                n=n
            )
            
            # Download images
            images = []
            for i, image_data in enumerate(response.data):
                print(f"📥 Downloading image {i+1}/{len(response.data)}...")
                
                image_url = image_data.url
                img_response = requests.get(image_url)
                img_response.raise_for_status()
                
                image = Image.open(BytesIO(img_response.content))
                images.append(image)
                print(f"✓ Image {i+1} ready: {image.size}")
            
            return images
            
        except Exception as e:
            print(f"❌ Generation error: {e}")
            raise
    
    def test_connection(self) -> bool:
        """Test connection to Azure OpenAI"""
        try:
            # Try a simple generation
            print("🔍 Testing Azure OpenAI connection...")
            response = self.client.images.generate(
                model=self.deployment_name,
                prompt="test",
                size="1024x1024",
                n=1
            )
            print("✓ Connection successful!")
            return True
        except Exception as e:
            print(f"❌ Connection failed: {e}")
            return False


def main():
    parser = argparse.ArgumentParser(
        description="Generate images using Azure OpenAI Service (modern SDK)"
    )
    
    parser.add_argument(
        "prompt",
        type=str,
        nargs="?",
        default=None,
        help="Text prompt describing the desired image"
    )
    
    parser.add_argument(
        "--size",
        type=str,
        default="1024x1024",
        choices=["256x256", "512x512", "1024x1024", "1792x1024", "1024x1792"],
        help="Image size (default: 1024x1024)"
    )
    
    parser.add_argument(
        "--quality",
        type=str,
        default="standard",
        choices=["standard", "hd"],
        help="Image quality: standard or hd (DALL-E 3 only, default: standard)"
    )
    
    parser.add_argument(
        "--style",
        type=str,
        default="vivid",
        choices=["vivid", "natural"],
        help="Image style: vivid or natural (DALL-E 3 only, default: vivid)"
    )
    
    parser.add_argument(
        "--n",
        type=int,
        default=1,
        help="Number of images to generate (1-10 for DALL-E 2, only 1 for DALL-E 3)"
    )
    
    parser.add_argument(
        "--deployment",
        type=str,
        default=None,
        help="Deployment name (default: from AZURE_OPENAI_DEPLOYMENT_NAME env var)"
    )
    
    parser.add_argument(
        "--output",
        type=str,
        default="azure_output.png",
        help="Output filename (default: azure_output.png)"
    )
    
    parser.add_argument(
        "--test",
        action="store_true",
        help="Test connection and exit"
    )
    
    args = parser.parse_args()
    
    # Initialize generator
    try:
        generator = AzureOpenAIImageGenerator(deployment_name=args.deployment)
    except ValueError as e:
        print(f"❌ {e}")
        sys.exit(1)
    
    # Test connection if requested
    if args.test:
        success = generator.test_connection()
        sys.exit(0 if success else 1)
    
    # Check for prompt
    if not args.prompt:
        print("❌ Error: Prompt is required!")
        print("\nUsage:")
        print('  python generate_azure.py "a beautiful sunset"')
        print("\nFor more options:")
        print("  python generate_azure.py --help")
        sys.exit(1)
    
    # Generate image
    try:
        images = generator.generate_image(
            prompt=args.prompt,
            size=args.size,
            quality=args.quality,
            style=args.style,
            n=args.n
        )
        
        # Save images
        if len(images) == 1:
            images[0].save(args.output)
            print(f"\n✅ Image saved: {args.output}")
        else:
            # Multiple images - save with numbers
            base_name = args.output.rsplit(".", 1)[0]
            ext = args.output.rsplit(".", 1)[1] if "." in args.output else "png"
            
            for i, image in enumerate(images, 1):
                filename = f"{base_name}_{i}.{ext}"
                image.save(filename)
                print(f"✅ Image {i} saved: {filename}")
        
        print(f"\n🎉 Generation complete!")
        print(f"📊 Generated {len(images)} image(s)")
        
    except Exception as e:
        print(f"\n❌ Generation failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
