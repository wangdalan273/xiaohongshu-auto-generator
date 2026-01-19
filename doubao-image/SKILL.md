---
name: doubao-image
description: Generate high-quality images using Doubao SeedDream model via Volcengine ARK API. Use this skill when users request: (1) AI-generated images, (2) Text-to-image generation, (3) Creating artwork, illustrations, or visual content, (4) Chinese prompts for image generation (Doubao excels at Chinese prompts), (5) Artistic styles like cyberpunk, surrealism, traditional Chinese art, etc. The skill supports various image sizes, watermark control, and both URL and base64 output formats.
---

# Doubao Image Generation

Generate high-quality images using Doubao SeedDream model, optimized for Chinese prompts and artistic styles.

## Prerequisites

**Install dependencies**:

```bash
pip install openai
```

**API Key Configuration** (choose one method):

### Method 1: Configuration File (Recommended) ✨

Create `config.json` in the skill directory:

```json
{
  "api_key": "your-api-key-here"
}
```

This is the easiest method - no environment variables needed!

### Method 2: Environment Variable (Temporary)

```bash
# Linux/macOS
export ARK_API_KEY='your-api-key'

# Windows PowerShell
$env:ARK_API_KEY='your-api-key'

# Windows CMD
set ARK_API_KEY=your-api-key
```

**Note**: This only works for the current terminal session.

### Method 3: Environment Variable (Permanent)

**Windows PowerShell (Admin)**:
```powershell
setx ARK_API_KEY "your-api-key" /M
```
Then restart PowerShell.

**Linux/macOS** - Add to `~/.bashrc` or `~/.zshrc`:
```bash
echo 'export ARK_API_KEY="your-api-key"' >> ~/.bashrc
source ~/.bashrc
```

### Method 4: Command Line Parameter

Pass API key directly when running the script:

```bash
python scripts/generate_image.py "prompt" --api-key "your-api-key"
```

---

**Priority Order**: The script will check for API key in this order:
1. `--api-key` parameter
2. `ARK_API_KEY` environment variable
3. `config.json` file

## Quick Start

Use the Python script to generate images:

```bash
python .claude/skills/doubao-image/scripts/generate_image.py \
  "一只在森林里的狐狸，油画风格" \
  --size 2K
```

## Parameters

- **prompt** (required): Image description in Chinese or English
- **--size, -s**: Image size (default: `2K`)
- **--no-watermark**: Disable watermark (enabled by default)
- **--format, -f**: Output format - `url` or `b64_json` (default: `url`)
- **--output, -o**: Save path for base64 format
- **--model, -m**: Model identifier (default: `doubao-seedream-4-0-250828`)

## Examples

**Generate with URL output**:
```bash
python scripts/generate_image.py \
  "赛博朋克风格的城市场景，霓虹灯，未来感" \
  --size 2K
```

**Generate without watermark and save to file**:
```bash
python scripts/generate_image.py \
  "抽象艺术风格的Logo，蓝色和金色" \
  --no-watermark \
  --format b64_json \
  --output ./logo.png
```

**Custom size and model**:
```bash
python scripts/generate_image.py \
  "山水画风格，传统中国水墨" \
  --size 1080p \
  --model doubao-seedream-4-0-250828
```

## Programmatic Usage

Import and use in Python code:

```python
from scripts.generate_image import generate_image

result = generate_image(
    prompt="星际穿越，黑洞，超现实主义",
    size="2K",
    watermark=True
)

if result["success"]:
    print(f"Image URL: {result['url']}")
else:
    print(f"Error: {result['error']}")
```

## Tips

- **Chinese prompts**: Doubao SeedDream excels at understanding Chinese prompts and cultural contexts
- **Artistic styles**: Mention specific styles like "油画" (oil painting), "水墨画" (ink wash), "赛博朋克" (cyberpunk)
- **Detail level**: Add descriptive details for better results: "光线追踪" (ray tracing), "景深" (depth of field), "电影级" (cinematic)
- **Aspect ratio and size**: Use size parameter to control dimensions
- **Watermark**: Enable watermark by default for content attribution, disable with `--no-watermark` for clean output

## Error Handling

The script returns structured results:

```python
{
  "success": True/False,
  "url": "...",  # or "b64_json": "..."
  "error": "..."  # only present if success=False
}
```

Common errors:
- **Missing API Key**: Configure via `config.json`, environment variable, or `--api-key` parameter
- **Invalid prompt**: Ensure prompt is descriptive enough
- **API errors**: Check API key validity and network connection

## Security Notes

⚠️ **Important**:
- Never commit `config.json` to version control (add to `.gitignore`)
- Never share your API Key publicly
- The `config.json` file is already created in this skill directory with your API key
- Rotate your API Key periodically for security
