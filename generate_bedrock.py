#!/usr/bin/env python3
"""
Text-to-Image Generation using AWS Bedrock (Stable Diffusion XL)
No local GPU required - fully cloud-based SaaS solution

AWS Bedrock was available in October 2023 with Stable Diffusion XL
https://aws.amazon.com/bedrock/
"""

import os
import argparse
import json
import base64
from pathlib import Path
from PIL import Image
from io import BytesIO
import boto3
from botocore.exceptions import ClientError


class AWSBedrockImageGenerator:
    """
    AWS Bedrock for Stable Diffusion XL image generation
    Available in October 2023 with stable API
    """
    
    def __init__(self, region_name=None, profile_name=None):
        """
        Initialize AWS Bedrock client
        
        Args:
            region_name: AWS region (or set AWS_DEFAULT_REGION env var)
                        Default: us-east-1
            profile_name: AWS profile name from ~/.aws/credentials
        
        AWS Authentication (in order of precedence):
        1. Environment variables (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY)
        2. AWS credentials file (~/.aws/credentials)
        3. IAM role (if running on EC2/Lambda)
        """
        # Determine region
        self.region_name = region_name or os.getenv("AWS_DEFAULT_REGION", "us-east-1")
        
        # Initialize Bedrock Runtime client
        session_kwargs = {"region_name": self.region_name}
        if profile_name:
            session_kwargs["profile_name"] = profile_name
        
        try:
            session = boto3.Session(**session_kwargs)
            self.bedrock_runtime = session.client(
                service_name="bedrock-runtime",
                region_name=self.region_name
            )
            
            print(f"✓ AWS Bedrock initialized")
            print(f"  Region: {self.region_name}")
            
        except Exception as e:
            raise Exception(
                f"Failed to initialize AWS Bedrock client: {e}\n"
                f"Please configure AWS credentials:\n"
                f"  1. Run: aws configure\n"
                f"  2. Or set: AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY\n"
                f"  3. Or use IAM role"
            )
    
    def generate_image(
        self,
        prompt,
        negative_prompt=None,
        width=1024,
        height=1024,
        cfg_scale=7.0,
        steps=30,
        seed=None,
        style_preset=None
    ):
        """
        Generate image using AWS Bedrock Stable Diffusion XL
        
        Args:
            prompt: Text description of the image
            negative_prompt: Things to avoid in the image
            width: Image width (1024, 768, 512, etc.)
            height: Image height (1024, 768, 512, etc.)
            cfg_scale: Guidance scale (7.0-15.0, higher = more prompt adherence)
            steps: Inference steps (30-50 recommended)
            seed: Random seed for reproducibility (0-4294967295)
            style_preset: Art style - "photographic", "digital-art", "cinematic", etc.
        
        Returns:
            PIL.Image
        """
        # Bedrock model ID for Stable Diffusion XL (October 2023)
        model_id = "stability.stable-diffusion-xl-v1"
        
        # Build request body
        body = {
            "text_prompts": [
                {
                    "text": prompt,
                    "weight": 1.0
                }
            ],
            "cfg_scale": cfg_scale,
            "steps": steps,
            "width": width,
            "height": height,
        }
        
        # Add negative prompt if provided
        if negative_prompt:
            body["text_prompts"].append({
                "text": negative_prompt,
                "weight": -1.0
            })
        
        # Add optional parameters
        if seed is not None:
            body["seed"] = seed
        
        if style_preset:
            body["style_preset"] = style_preset
        
        print(f"\n🎨 Generating image with AWS Bedrock (SDXL)...")
        print(f"   Prompt: '{prompt}'")
        print(f"   Size: {width}×{height}")
        print(f"   Steps: {steps}, CFG Scale: {cfg_scale}")
        if style_preset:
            print(f"   Style: {style_preset}")
        
        try:
            # Invoke model
            response = self.bedrock_runtime.invoke_model(
                modelId=model_id,
                body=json.dumps(body),
                contentType="application/json",
                accept="application/json"
            )
            
            # Parse response
            response_body = json.loads(response["body"].read())
            
            # Check for errors
            if "message" in response_body:
                raise Exception(f"API Error: {response_body['message']}")
            
            # Get base64 image
            if "artifacts" not in response_body or len(response_body["artifacts"]) == 0:
                raise Exception("No image generated in response")
            
            image_base64 = response_body["artifacts"][0]["base64"]
            
            # Decode image
            image_data = base64.b64decode(image_base64)
            image = Image.open(BytesIO(image_data))
            
            print(f"   ✓ Image generated successfully!")
            
            # Print seed if it was auto-generated
            if "seed" in response_body["artifacts"][0]:
                actual_seed = response_body["artifacts"][0]["seed"]
                print(f"   Seed: {actual_seed} (use this to reproduce)")
            
            return image
            
        except ClientError as e:
            error_code = e.response["Error"]["Code"]
            error_msg = e.response["Error"]["Message"]
            
            if error_code == "AccessDeniedException":
                raise Exception(
                    f"Access denied: {error_msg}\n"
                    f"Please ensure:\n"
                    f"  1. AWS Bedrock is enabled in your region ({self.region_name})\n"
                    f"  2. Your AWS account has Bedrock access\n"
                    f"  3. You have granted access to Stable Diffusion XL model\n"
                    f"  4. IAM permissions include bedrock:InvokeModel"
                )
            elif error_code == "ResourceNotFoundException":
                raise Exception(
                    f"Model not found: {error_msg}\n"
                    f"Please ensure Stable Diffusion XL is available in {self.region_name}"
                )
            elif error_code == "ThrottlingException":
                raise Exception(
                    f"Rate limit exceeded: {error_msg}\n"
                    f"Please wait a moment and try again"
                )
            else:
                raise Exception(f"AWS Error ({error_code}): {error_msg}")
                
        except Exception as e:
            raise Exception(f"Error generating image: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate images using AWS Bedrock (Stable Diffusion XL)"
    )
    parser.add_argument(
        "prompt",
        type=str,
        help="Text prompt describing the image"
    )
    parser.add_argument(
        "--output", "-o",
        type=str,
        default="bedrock_output.png",
        help="Output image path (default: bedrock_output.png)"
    )
    parser.add_argument(
        "--negative",
        type=str,
        help="Negative prompt (things to avoid)"
    )
    parser.add_argument(
        "--width",
        type=int,
        default=1024,
        help="Image width (default: 1024)"
    )
    parser.add_argument(
        "--height",
        type=int,
        default=1024,
        help="Image height (default: 1024)"
    )
    parser.add_argument(
        "--steps",
        type=int,
        default=30,
        help="Number of inference steps (default: 30)"
    )
    parser.add_argument(
        "--cfg-scale",
        type=float,
        default=7.0,
        help="Guidance scale (default: 7.0)"
    )
    parser.add_argument(
        "--seed",
        type=int,
        help="Random seed for reproducibility"
    )
    parser.add_argument(
        "--style",
        type=str,
        choices=[
            "photographic", "digital-art", "cinematic", "anime", 
            "comic-book", "fantasy-art", "line-art", "origami",
            "3d-model", "analog-film", "neon-punk", "isometric"
        ],
        help="Art style preset"
    )
    parser.add_argument(
        "--region",
        type=str,
        help="AWS region (default: us-east-1 or AWS_DEFAULT_REGION)"
    )
    parser.add_argument(
        "--profile",
        type=str,
        help="AWS profile name from ~/.aws/credentials"
    )
    
    args = parser.parse_args()
    
    try:
        # Initialize AWS Bedrock
        generator = AWSBedrockImageGenerator(
            region_name=args.region,
            profile_name=args.profile
        )
        
        # Generate image
        image = generator.generate_image(
            prompt=args.prompt,
            negative_prompt=args.negative,
            width=args.width,
            height=args.height,
            steps=args.steps,
            cfg_scale=args.cfg_scale,
            seed=args.seed,
            style_preset=args.style
        )
        
        # Save image
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        image.save(output_path)
        
        print(f"\n✓ Image saved: {output_path}")
        print("\n✓ Generation complete!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
