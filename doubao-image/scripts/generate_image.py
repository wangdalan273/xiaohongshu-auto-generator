#!/usr/bin/env python3
"""
Doubao SeedDream Image Generation Script

This script generates images using the Doubao SeedDream model via Volcengine ARK API.
Compatible with OpenAI SDK.
"""

import os
import sys
import json
import argparse
from pathlib import Path
from openai import OpenAI


def get_api_key(api_key: str = None):
    """
    Get API key from multiple sources in order of priority:
    1. Direct parameter
    2. Environment variable ARK_API_KEY
    3. Configuration file

    Args:
        api_key: API key passed as parameter

    Returns:
        str: API key or None
    """
    # Priority 1: Direct parameter
    if api_key:
        return api_key

    # Priority 2: Environment variable
    env_key = os.environ.get("ARK_API_KEY")
    if env_key:
        return env_key

    # Priority 3: Configuration file
    config_file = Path(__file__).parent.parent / "config.json"
    if config_file.exists():
        try:
            with open(config_file, 'r') as f:
                config = json.load(f)
                if config.get("api_key"):
                    return config["api_key"]
        except Exception:
            pass

    return None


def generate_image(
    prompt: str,
    size: str = "2K",
    watermark: bool = True,
    response_format: str = "url",
    model: str = "doubao-seedream-4-0-250828",
    api_key: str = None,
    base_url: str = "https://ark.cn-beijing.volces.com/api/v3"
):
    """
    Generate an image using Doubao SeedDream model.

    Args:
        prompt: Text description of the image to generate
        size: Image size (e.g., "2K", "1080p")
        watermark: Whether to add watermark to the generated image
        response_format: Response format, either "url" or "b64_json"
        model: Model identifier
        api_key: API key (defaults to ARK_API_KEY environment variable)
        base_url: API base URL

    Returns:
        dict: Response containing image URL or base64 data
    """
    # Get API key from multiple sources
    api_key = get_api_key(api_key)
    if not api_key:
        return {
            "success": False,
            "error": "API Key not found. Please set it via:\n  1. --api-key parameter\n  2. ARK_API_KEY environment variable\n  3. config.json file in skill directory"
        }

    # Initialize client
    try:
        client = OpenAI(
            base_url=base_url,
            api_key=api_key,
        )
    except Exception as e:
        return {
            "success": False,
            "error": f"Failed to initialize client: {str(e)}"
        }

    # Generate image
    try:
        response = client.images.generate(
            model=model,
            prompt=prompt,
            size=size,
            response_format=response_format,
            extra_body={
                "watermark": watermark,
            },
        )

        # Extract result
        if response_format == "url":
            result = {
                "success": True,
                "url": response.data[0].url,
                "format": "url"
            }
        else:  # b64_json
            result = {
                "success": True,
                "b64_json": response.data[0].b64_json,
                "format": "b64_json"
            }

        return result

    except Exception as e:
        return {
            "success": False,
            "error": f"Image generation failed: {str(e)}"
        }


def save_base64_image(b64_data: str, output_path: str):
    """
    Save base64 image data to a file.

    Args:
        b64_data: Base64 encoded image data
        output_path: Path to save the image
    """
    import base64

    # Remove data URL prefix if present
    if b64_data.startswith('data:image'):
        b64_data = b64_data.split(',', 1)[1]

    # Decode and save
    image_data = base64.b64decode(b64_data)
    Path(output_path).write_bytes(image_data)

    return output_path


def main():
    """Command-line interface for image generation."""
    parser = argparse.ArgumentParser(
        description="Generate images using Doubao SeedDream model"
    )
    parser.add_argument(
        "prompt",
        help="Text description of the image to generate"
    )
    parser.add_argument(
        "--size", "-s",
        default="2K",
        help="Image size (default: 2K)"
    )
    parser.add_argument(
        "--no-watermark",
        action="store_true",
        help="Disable watermark on generated image"
    )
    parser.add_argument(
        "--format", "-f",
        choices=["url", "b64_json"],
        default="url",
        help="Response format (default: url)"
    )
    parser.add_argument(
        "--output", "-o",
        help="Output file path (only used with b64_json format)"
    )
    parser.add_argument(
        "--model", "-m",
        default="doubao-seedream-4-0-250828",
        help="Model identifier"
    )
    parser.add_argument(
        "--api-key",
        help="API key (defaults to ARK_API_KEY environment variable)"
    )

    args = parser.parse_args()

    # Generate image
    result = generate_image(
        prompt=args.prompt,
        size=args.size,
        watermark=not args.no_watermark,
        response_format=args.format,
        model=args.model,
        api_key=args.api_key
    )

    # Output result
    if result["success"]:
        if args.format == "url":
            print(result["url"])
        else:  # b64_json
            if args.output:
                save_base64_image(result["b64_json"], args.output)
                print(f"Image saved to: {args.output}")
            else:
                print(result["b64_json"])
    else:
        print(f"Error: {result['error']}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
