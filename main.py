#!/usr/bin/env python3
"""
Image Glitcher - Main Interface

This is the main entry point for the image glitching application.
It provides a user interface for selecting different glitch algorithms
and handles file operations through modular components.

Author: Your Name
Date: 2025-07-19
"""

import sys
from typing import Optional
from PIL import Image

# Import our custom modules
from glitch_algorithms import (
    load_and_glitch_image,
    glitch_image_every_third_position,
    continuous_bit_stream_glitch,
    bit_deletion_glitch,
    merge_on_bit_level,
    image_merge,
    px_merge,
)
from file_utils import (
    setup_directories,
    generate_output_filename,
    get_timestamp,
    get_default_image_path
)


def display_menu() -> None:
    """Display the glitch type selection menu."""
    print("\nChoose glitch type:")
    print("1. Regular bit-flip glitch (every other bit within bytes)")
    print("2. Every-third-position glitch (invert bytes at every third position)")
    print("3. Continuous bit stream glitch (flip every Nth bit across all data)")
    print("4. Bit deletion glitch (delete every Nth bit and reconstruct smaller image)")
    print("5. merge images on bit level")
    print("6. merge images using pixel average")
    print("7. merge images alternating by pixel rgb values")


def get_user_choice() -> str:
    """Get and validate user's glitch type choice."""
    return input("Enter choice (1, 2, 3, 4, 5, 6 or 7): ").strip()


def get_interval_input(glitch_name: str) -> int:
    """Get interval input for glitch algorithms that require it."""
    while True:
        try:
            n = int(input(f"Enter the interval (N) for {glitch_name}: "))
            if n > 0:
                return n
            else:
                print("Please enter a positive integer.")
        except ValueError:
            print("Please enter a valid integer.")


def process_glitch(choice: str, image_path_a: str, image_path_b: str , timestamp: str) -> tuple[Optional[Image.Image], str, str]:
    """
    Process the selected glitch type and return the result.

    Args:
        choice (str): User's choice of glitch type
        image_path (str): Path to input image
        timestamp (str): Timestamp for filename generation

    Returns:
        tuple: (glitched_image, glitch_type_name, output_filename)
    """
    if choice == "2":
        glitched_image = glitch_image_every_third_position(image_path_a)
        glitch_type = "Every-third-position"
        output_path = generate_output_filename("every_third", timestamp)

    elif choice == "3":
        n = get_interval_input("flipping bits")
        glitched_image = continuous_bit_stream_glitch(image_path_a, n)
        glitch_type = "Continuous bit stream"
        output_path = generate_output_filename("continuous_bitstream", timestamp, n=n)

    elif choice == "4":
        n = get_interval_input("deleting bits")
        glitched_image = bit_deletion_glitch(image_path_a, n)
        glitch_type = "Bit deletion"
        output_path = generate_output_filename("bit_deletion", timestamp, n=n)

    elif choice == "5":
        glitched_image = merge_on_bit_level(image_path_a, image_path_b)
        glitch_type = "Merge two images on bit level"
        output_path = generate_output_filename("bit_merge", timestamp)

    elif choice == "6":
        glitched_image = image_merge(image_path_a, image_path_b)
        glitch_type = "Merge two images with px averaging"
        output_path = generate_output_filename("image_merge", timestamp)

    elif choice == "7":
        glitched_image = px_merge(image_path_a, image_path_b)
        glitch_type = "Merge two images with px rgb value alternation"
        output_path = generate_output_filename("px_merge", timestamp)

    else:  # Default to regular glitch
        glitched_image = load_and_glitch_image(image_path_a)
        glitch_type = "Regular"
        output_path = generate_output_filename("regular", timestamp)

    return glitched_image, glitch_type, output_path


def main() -> None:
    """Main function that orchestrates the image glitching process."""
    print("Image Glitcher")
    print("=" * 30)

    # Setup directories and get timestamp
    setup_directories()
    timestamp = get_timestamp()

    # Get image path
    if len(sys.argv) > 1:
        image_path_a = sys.argv[1]
    else:
        image_path_a = get_default_image_path()

    # Initialize second image path as None
    image_path_b = None

    # Process the image
    try:
        # Display menu and get user choice
        display_menu()
        choice = get_user_choice()

        # For bit merging, image merging we need a second image
        if choice == "5" or choice == "6" or choice == "7":
            print("\nBit merging requires two images.")
            if len(sys.argv) > 2:
                image_path_b = sys.argv[2]
            else:
                image_path_b = input("Enter path to second image (or press Enter for default): ").strip()
                if not image_path_b:
                    image_path_b = "assets/inputs/second_image.jpg"  # Default second image

            print(f"First image: {image_path_a}")
            print(f"Second image: {image_path_b}")

        # Process the selected glitch
        glitched_image, glitch_type, output_path = process_glitch(choice, image_path_a, image_path_b, timestamp)

        # Save the result
        if glitched_image:
            glitched_image.save(output_path, 'JPEG')
            print(f"\n{glitch_type} glitched image saved to: {output_path}")
        else:
            print("Failed to process image")

    except Exception as e:
        print(f"Error processing image: {e}")


if __name__ == "__main__":
    main()
    #for i in range(100, 20000, 100):  # Every 100th step: 100, 200, 300, etc.
    #    print(f"Processing with interval {i}...")
    #    glitched_image = bit_deletion_glitch("assets/inputs/IMG_6535.jpg", i)
    #    if glitched_image:
    #        timestamp = get_timestamp()
    #        output_path = generate_output_filename("bit_deletion", timestamp, n=i)
    #        glitched_image.save(output_path, 'JPEG')
    #        print(f"Saved: {output_path}")

