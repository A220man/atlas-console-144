"""
Contrast ratio calculation for accessibility compliance.

Implements the WCAG contrast ratio formula per WCAG 2.1.
Normal text AA threshold: 4.5:1
Large text AA threshold: 3.0:1

Colors are specified as hex strings (e.g. "#ffffff", "#000000").
"""

import re


def _hex_to_luminance(hex_color: str) -> float:
    """Convert a hex color to relative luminance per WCAG 2.1."""

    # Remove # if present and normalize to 3 or 6 digit form
    hex_color = hex_color.lstrip("#")
    # Expand 3-digit to 6-digit
    if len(hex_color) == 3:
        hex_color = "".join(c + c for c in hex_color)

    # Parse RGB components
    r = int(hex_color[0:2], 16) / 255.0
    g = int(hex_color[2:4], 16) / 255.0
    b = int(hex_color[4:6], 16) / 255.0

    # Apply sRGB encoding inverse
    def _channel(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r_lin = _channel(r)
    g_lin = _channel(g)
    b_lin = _channel(b)

    # Relative luminance weights
    return 0.2126 * r_lin + 0.7152 * g_lin + 0.0722 * b_lin


def contrast_ratio(foreground: str, background: str = "#ffffff") -> float:
    """Return the contrast ratio between foreground and background."""

    lum_foreground = _hex_to_luminance(foreground)
    lum_background = _hex_to_luminance(background)

    # The lighter color is the denominator
    lighter = max(lum_foreground, lum_background)
    darker = min(lum_foreground, lum_background)

    # Avoid division by zero
    if darker == 0:
        return 100.0  # Maximum contrast with black

    return (lighter + 0.05) / (darker + 0.05)


def is_aa_compliant_normal(foreground: str, background: str = "#ffffff") -> bool:
    """Check if normal text meets AA contrast threshold (4.5:1)."""

    return contrast_ratio(foreground, background) >= 4.5


def is_aa_compliant_large(foreground: str, background: str = "#ffffff") -> bool:
    """Check if large text meets AA contrast threshold (3.0:1)."""

    return contrast_ratio(foreground, background) >= 3.0
