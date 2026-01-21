"""
File Utilities Module

This module contains utility functions for file handling, directory management,
and filename generation for the image glitcher project.
"""

import os
from datetime import datetime


def setup_directories() -> None:
    """
    Create the necessary input and output directories if they don't exist.
    """
    os.makedirs("assets/inputs", exist_ok=True)
    os.makedirs("assets/outputs", exist_ok=True)


def generate_output_filename(glitch_type: str, timestamp: str, **kwargs) -> str:
    """
    Generate a unique output filename based on glitch type and parameters.

    Args:
        glitch_type (str): Type of glitch being applied
        timestamp (str): Timestamp string for uniqueness
        **kwargs: Additional parameters specific to glitch type

    Returns:
        str: Generated filename with path
    """
    if glitch_type == "regular":
        return f"assets/outputs/glitched_regular_{timestamp}.jpg"
    elif glitch_type == "every_third":
        return f"assets/outputs/glitched_every3rd_{timestamp}.jpg"
    elif glitch_type == "continuous_bitstream":
        n = kwargs.get('n', 'unknown')
        return f"assets/outputs/glitched_bitstream_N{n}_{timestamp}.jpg"
    elif glitch_type == "bit_deletion":
        n = kwargs.get('n', 'unknown')
        return f"assets/outputs/glitched_bitdel_N{n}_{timestamp}.jpg"
    elif glitch_type == "bit_merge":
        return f"assets/outputs/glitched_bitmerge_{timestamp}.jpg"
    elif glitch_type == "image_merge":
        return f"assets/outputs/glitched_imagemerge_{timestamp}.jpg"
    elif glitch_type == "px_merge":
        return f"assets/outputs/glitched_pxmerge_{timestamp}.jpg"
    else:
        return f"assets/outputs/glitched_unknown_{timestamp}.jpg"


def get_timestamp() -> str:
    """
    Generate a timestamp string for filename uniqueness.

    Returns:
        str: Formatted timestamp string
    """
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def get_default_image_path() -> str:
    """
    Get the default input image path.

    Returns:
        str: Default image file path
    """
    return "assets/inputs/IMG_6535.jpg"
