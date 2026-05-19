#!/usr/bin/env python3
"""
Text-to-Image Generation using Azure OpenAI Service (DALL-E)
No local GPU required - fully cloud-based SaaS solution

Azure OpenAI Service was available in October 2023
https://azure.microsoft.com/en-us/products/ai-services/openai-service
"""

import os
import argparse
import requests
import time
from pathlib import Path
from PIL import Image
from io import BytesIO
import json


class AzureOpenAIImageGenerator:
    """
    Azure OpenAI Service for DALL-E 2 image generation
    Available in October 2023 with stable API
    """
    
    def __init__(self, api_key=None, endpoint=None, api_version=None):
        """
        Initialize Azure OpenAI client
        
        Args:
            api_key: Azure OpenAI API key (or set AZURE_OPENAI_KEY env var)
            endpoint: Azure OpenAI endpoint URL (or set AZURE_OPENAI_ENDPOINT env var)
            api_version: API version (or set AZURE_OPENAI_API_VERSION env var)
                        If not specified, tries common versions in order:
                        - 2024-02-01 (stable GA version)
                        - 2023-12-01-preview
                        - 2023-06-01-preview (legacy)
        """
        # Auto-detect API version if not provided
        if api_version is None:
            api_version = os.getenv("AZURE_OPENAI_API_VERSION")
        
        if api_version is None:
            # Try common versions (newest first)
            api_version = "2024-02-01"  # GA version from early 2024
            print("⚠ No API version specified, using default: 2024-02-01")
            print("  Set AZURE_OPENAI_API_VERSION env var if different")
        
        self.api_version = api_version
        self.api_key = api_key or os.getenv("AZURE_OPENAI_KEY")
        self.endpoint = endpoint or os.getenv("AZURE_OPENAI_ENDPOINT")
        
        if not self.api_key:
            raise ValueError(
                "Azure OpenAI API key not provided. Set AZURE_OPENAI_KEY environment variable "
                "or pass api_key parameter."
            )
        
        if not self.endpoint:
            raise ValueError(
                "Azure OpenAI endpoint not provided. Set AZURE_OPENAI_ENDPOINT environment variable "
                "or pass endpoint parameter. Format: https://YOUR-RESOURCE.openai.azure.com/"
            )
        
        # Remove trailing slash if present
        self.endpoint = self.endpoint.rstrip('/')
        
        print(f"✓ Azure OpenAI Service initialized")
        print(f"  Endpoint: {self.endpoint}")
        print(f"  API Version: {self.api_version}")
    
    def generate_image(
        self,
        prompt,
        size="512x512",
        n=1,
        deployment_name="dall-e-2"
    ):
        """
        Generate image using Azure OpenAI DALL-E
        
        Args:
            prompt: Text description of the image
            size: Image size - "256x256", "512x512", or "1024x1024"
            n: Number of images to generate (1-10)
            deployment_name: Your Azure deployment name for DALL-E
        
        Returns:
            PIL.Image or list of PIL.Image objects
        """
        # Validate size
        valid_sizes = ["256x256", "512x512", "1024x1024"]
        if size not in valid_sizes:
            raise ValueError(f"Size must be one of {valid_sizes}")
        
        # Build API URL
        url = f"{self.endpoint}/openai/deployments/{deployment_name}/images/generations"
        
        # Set headers
        headers = {
            "api-key": self.api_key,
            "Content-Type": "application/json"
        }
        
        # Build request body
        data = {
            "prompt": prompt,
            "n": n,
            "size": size
        }
        
        # Add API version as query parameter
        params = {
            "api-version": self.api_version
        }
        
        print(f"\n🎨 Generating image with Azure OpenAI (DALL-E)...")
        print(f"   Prompt: '{prompt}'")
        print(f"   Size: {size}")
        print(f"   Count: {n}")
        
        try:
            # Make request
            response = requests.post(
                url,
                headers=headers,
                params=params,
                json=data,
                timeout=120  # DALL-E can take time
            )
            
            # Check for errors
            if response.status_code != 200:
                error_detail = response.json() if response.text else response.text
                raise Exception(
                    f"Azure OpenAI API error ({response.status_code}): {error_detail}"
                )
            
            # Parse response
            result = response.json()
            
            if "data" not in result:
                raise Exception(f"Unexpected response format: {result}")
            
            # Download images
            images = []
            for i, image_data in enumerate(result["data"]):
                if "url" in image_data:
                    # Download from URL
                    img_response = requests.get(image_data["url"], timeout=30)
                    img = Image.open(BytesIO(img_response.content))
                    images.append(img)
                    print(f"   ✓ Image {i+1}/{n} generated")
                elif "b64_json" in image_data:
                    # Decode base64
                    import base64
                    img_data = base64.b64decode(image_data["b64_json"])
                    img = Image.open(BytesIO(img_data))
                    images.append(img)
                    print(f"   ✓ Image {i+1}/{n} generated")
            
            # Return single image or list
            return images[0] if len(images) == 1 else images
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"Network error: {e}")
        except Exception as e:
            raise Exception(f"Error generating image: {e}")
    
    def generate_variations(
        self,
        image_path,
        n=1,
        size="512x512",
        deployment_name="dall-e-2"
    ):
        """
        Create variations of an existing image
        
        Args:
            image_path: Path to PNG image (must be square, max 4MB)
            n: Number of variations (1-10)
            size: Output size
            deployment_name: Azure deployment name
        
        Returns:
            PIL.Image or list of PIL.Image objects
        """
        url = f"{self.endpoint}/openai/deployments/{deployment_name}/images/variations"
        
        headers = {
            "api-key": self.api_key
        }
        
        params = {
            "api-version": self.api_version
        }
        
        # Prepare image file
        with open(image_path, 'rb') as f:
            files = {
                'image': (Path(image_path).name, f, 'image/png')
            }
            
            data = {
                'n': str(n),
                'size': size
            }
            
            print(f"\n🎨 Creating variations with Azure OpenAI...")
            print(f"   Source: {image_path}")
            print(f"   Size: {size}")
            print(f"   Count: {n}")
            
            response = requests.post(
                url,
                headers=headers,
                params=params,
                files=files,
                data=data,
                timeout=120
            )
        
        if response.status_code != 200:
            error_detail = response.json() if response.text else response.text
            raise Exception(f"Azure OpenAI API error ({response.status_code}): {error_detail}")
        
        result = response.json()
        
        # Download variations
        images = []
        for i, image_data in enumerate(result["data"]):
            if "url" in image_data:
                img_response = requests.get(image_data["url"], timeout=30)
                img = Image.open(BytesIO(img_response.content))
                images.append(img)
                print(f"   ✓ Variation {i+1}/{n} generated")
        
        return images[0] if len(images) == 1 else images


def main():
    parser = argparse.ArgumentParser(
        description="Generate images using Azure OpenAI Service (DALL-E)"
    )
    parser.add_argument(
        "prompt",
        type=str,
        help="Text prompt describing the image"
    )
    parser.add_argument(
        "--output", "-o",
        type=str,
        default="azure_output.png",
        help="Output image path (default: azure_output.png)"
    )
    parser.add_argument(
        "--size", "-s",
        type=str,
        default="512x512",
        choices=["256x256", "512x512", "1024x1024"],
        help="Image size (default: 512x512)"
    )
    parser.add_argument(
        "--count", "-n",
        type=int,
        default=1,
        help="Number of images to generate (1-10, default: 1)"
    )
    parser.add_argument(
        "--deployment",
        type=str,
        default="dall-e-2",
        help="Azure deployment name (default: dall-e-2)"
    )
    parser.add_argument(
        "--api-key",
        type=str,
        help="Azure OpenAI API key (or set AZURE_OPENAI_KEY env var)"
    )
    parser.add_argument(
        "--endpoint",
        type=str,
        help="Azure OpenAI endpoint (or set AZURE_OPENAI_ENDPOINT env var)"
    )
    parser.add_argument(
        "--api-version",
        type=str,
        help="Azure API version (default: 2024-02-01, or set AZURE_OPENAI_API_VERSION)"
    )
    
    args = parser.parse_args()
    
    try:
        # Initialize Azure OpenAI
        generator = AzureOpenAIImageGenerator(
            api_key=args.api_key,
            endpoint=args.endpoint,
            api_version=args.api_version
        )
        
        # Generate image(s)
        result = generator.generate_image(
            prompt=args.prompt,
            size=args.size,
            n=args.count,
            deployment_name=args.deployment
        )
        
        # Save image(s)
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        if isinstance(result, list):
            # Multiple images
            for i, img in enumerate(result):
                # Add number to filename
                stem = output_path.stem
                suffix = output_path.suffix
                numbered_path = output_path.parent / f"{stem}_{i+1}{suffix}"
                img.save(numbered_path)
                print(f"\n✓ Image saved: {numbered_path}")
        else:
            # Single image
            result.save(output_path)
            print(f"\n✓ Image saved: {output_path}")
        
        print("\n✓ Generation complete!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
