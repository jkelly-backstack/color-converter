#!/usr/bin/env python3
"""
Color Converter - Convert between RGB, HEX, HSL, HSV, and CSS color formats.
"""

import argparse
import re
import json
from typing import Tuple, Dict


def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    """Convert HEX to RGB."""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """Convert RGB to HEX."""
    return f'#{r:02x}{g:02x}{b:02x}'.upper()


def rgb_to_hsv(r: int, g: int, b: int) -> Tuple[float, float, float]:
    """Convert RGB to HSV."""
    r, g, b = r/255, g/255, b/255
    max_c = max(r, g, b)
    min_c = min(r, g, b)
    diff = max_c - min_c
    
    h = 0
    if diff == 0:
        h = 0
    elif max_c == r:
        h = (60 * ((g - b) / diff) + 360) % 360
    elif max_c == g:
        h = (60 * ((b - r) / diff) + 120) % 360
    else:
        h = (60 * ((r - g) / diff) + 240) % 360
    
    s = 0 if max_c == 0 else (diff / max_c) * 100
    v = max_c * 100
    
    return round(h, 2), round(s, 2), round(v, 2)


def hsv_to_rgb(h: float, s: float, v: float) -> Tuple[int, int, int]:
    """Convert HSV to RGB."""
    h = h / 360
    s = s / 100
    v = v / 100
    
    i = int(h * 6)
    f = h * 6 - i
    p = v * (1 - s)
    q = v * (1 - f * s)
    t = v * (1 - (1 - f) * s)
    
    r, g, b = 0, 0, 0
    if i % 6 == 0:
        r, g, b = v, t, p
    elif i % 6 == 1:
        r, g, b = q, v, p
    elif i % 6 == 2:
        r, g, b = p, v, t
    elif i % 6 == 3:
        r, g, b = p, q, v
    elif i % 6 == 4:
        r, g, b = t, p, v
    else:
        r, g, b = v, p, q
    
    return int(r * 255), int(g * 255), int(b * 255)


def rgb_to_hsl(r: int, g: int, b: int) -> Tuple[float, float, float]:
    """Convert RGB to HSL."""
    r, g, b = r/255, g/255, b/255
    max_c = max(r, g, b)
    min_c = min(r, g, b)
    diff = max_c - min_c
    
    l = (max_c + min_c) / 2
    
    if diff == 0:
        h = s = 0
    else:
        s = diff / (1 - abs(2 * l - 1)) if l not in (0, 1) else 0
        if max_c == r:
            h = (60 * ((g - b) / diff) + 360) % 360
        elif max_c == g:
            h = (60 * ((b - r) / diff) + 120) % 360
        else:
            h = (60 * ((r - g) / diff) + 240) % 360
    
    return round(h, 2), round(s * 100, 2), round(l * 100, 2)


def parse_color(color: str) -> Dict:
    """Parse any color format and return all formats."""
    color = color.strip().lower()
    
    # HEX
    if re.match(r'^#?[0-9a-f]{3,6}$', color):
        hex_color = color if color.startswith('#') else f'#{color}'
        r, g, b = hex_to_rgb(hex_color)
    # RGB
    elif re.match(r'^rgb\s*\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)$', color):
        match = re.match(r'^rgb\s*\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)$', color)
        r, g, b = int(match.group(1)), int(match.group(2)), int(match.group(3))
        hex_color = rgb_to_hex(r, g, b)
    else:
        raise ValueError(f"Unknown color format: {color}")
    
    h, s, v = rgb_to_hsv(r, g, b)
    h2, s2, l = rgb_to_hsl(r, g, b)
    
    return {
        'hex': hex_color,
        'rgb': f'rgb({r}, {g}, {b})',
        'hsv': f'hsv({h}, {s}%, {v}%)',
        'hsl': f'hsl({h2}, {s2}%, {l}%)',
        'decimal': r * 256**2 + g * 256 + b
    }


def main():
    parser = argparse.ArgumentParser(
        description="Convert between color formats (HEX, RGB, HSV, HSL)"
    )
    parser.add_argument('color', nargs='?', help='Color to convert (HEX or RGB)')
    parser.add_argument('-f', '--format', choices=['hex', 'rgb', 'hsv', 'hsl', 'all'],
                        default='all', help='Output format')
    parser.add_argument('-j', '--json', action='store_true', help='JSON output')
    
    args = parser.parse_args()
    
    if args.color:
        try:
            result = parse_color(args.color)
            if args.format == 'all':
                output = json.dumps(result, indent=2) if args.json else result
            else:
                output = result.get(args.format, result.get('hex'))
            print(output)
        except ValueError as e:
            print(f"Error: {e}")
        return
    
    parser.print_help()


if __name__ == "__main__":
    main()
