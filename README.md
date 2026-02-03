# Color Converter

Convert between color formats: HEX, RGB, HSV, HSL.

## Features

- Bidirectional conversion
- All major formats supported
- Batch processing
- JSON output
- Zero dependencies

## Usage

### Single conversion
```bash
python color_converter.py "#FF5733"
# Output: {"hex": "#FF5733", "rgb": "rgb(255, 87, 51)", ...}

python color_converter.py "rgb(255, 87, 51)" -f hex
# Output: #FF5733
```

### All formats
```bash
python color_converter.py "#FF5733" --json
```

### RGB input
```bash
python color_converter.py "rgb(100, 200, 50)"
```

## Use Cases

- Web development (CSS colors)
- Design tool integration
- Data visualization
- Image processing

## Support

If this tool helps you, consider supporting development:
- GitHub Sponsors: @aidencole
- Ko-fi: ko-fi.com/aidencole
