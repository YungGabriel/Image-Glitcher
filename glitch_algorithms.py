"""
Glitch Algorithms Module

This module contains all the image glitching algorithms for the image glitcher project.
Each function implements a different approach to manipulating image pixel data at the bit level.
"""

import os
from typing import Optional, Tuple
from PIL import Image


def load_and_preprocess_image(image_path: str, processing_level: str = "byte") -> Tuple[Image.Image, bytearray]:
    """
    Load an image and preprocess it for glitch operations.

    Args:
        image_path (str): Path to the image file
        processing_level (str): "byte" for byte-level processing, "bit" for bit-level processing

    Returns:
        Tuple[Image.Image, bytearray]: Original image and pixel data as mutable bytearray
        - For byte-level: bytearray contains raw pixel bytes
        - For bit-level: bytearray contains individual bits (each byte represents one bit: 0 or 1)

    Raises:
        FileNotFoundError: If image file doesn't exist
        ValueError: If processing_level is not "byte" or "bit"
        Exception: If image loading or processing fails
    """
    # Validate processing level
    if processing_level not in ["byte", "bit"]:
        raise ValueError(f"processing_level must be 'byte' or 'bit', got: {processing_level}")
    
    # Check if file exists
    print("image path", image_path)
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image file not found: {image_path}")

    # Load the image
    print(f"Loading image from: {image_path}")
    image = Image.open(image_path)

    # Convert to RGB if necessary
    if image.mode != 'RGB':
        image = image.convert('RGB')

    print(f"Image format: {image.format}")
    print(f"Image size: {image.size}")
    print(f"Image mode: {image.mode}")

    # Get raw pixel data as bytes
    pixel_bytes = image.tobytes()
    print(f"Raw pixel data size: {len(pixel_bytes)} bytes")

    if processing_level == "byte":
        # Convert bytes to a mutable bytearray for byte manipulation
        pixel_data = bytearray(pixel_bytes)
        print(f"Byte-level processing: {len(pixel_data)} bytes")
    else:  # processing_level == "bit"
        # Convert bytes to individual bits for bit-level manipulation
        bit_array = []
        for byte in pixel_bytes:
            # Extract each bit from the byte (8 bits per byte)
            for i in range(8):
                bit = (byte >> (7 - i)) & 1  # Extract bit from MSB to LSB
                bit_array.append(bit)
        
        pixel_data = bytearray(bit_array)
        print(f"Bit-level processing: {len(pixel_data)} bits ({len(pixel_data)//8} bytes)")

    return image, pixel_data


def load_and_glitch_image(image_path: str) -> Optional[Image.Image]:
    """
    Load an image and apply bit-level glitch effects to raw pixel data.

    Args:
        image_path (str): Path to the image file

    Returns:
        Optional[Image.Image]: Glitched image or None if failed
    """
    try:
        image, pixel_data = load_and_preprocess_image(image_path, processing_level="bit")

        # Apply bit-level glitch: flip every other bit
        print("Applying bit-level glitch effects...")
        for i in range(len(pixel_data)):
            # Flip the bit: '0' becomes '1', '1' becomes '0'
            pixel_data[i] = 1 - pixel_data[i]

        # Convert back to bytes
        pixel_bytes = bytearray()
        for i in range(0, len(pixel_data), 8):
            byte_bits = pixel_data[i:i+8]
            pixel_bytes.append(sum([byte_bits[j] << (7 - j) for j in range(8)]))

        # Create new image from modified pixel data
        width, height = image.size
        glitched_image = Image.frombytes('RGB', (width, height), bytes(pixel_bytes))

        print("Bit-level glitch applied successfully!")
        return glitched_image

    except Exception as e:
        print(f"Error loading/glitching image: {e}")
        return None


def glitch_image_every_third_position(image_path: str) -> Optional[Image.Image]:
    """
    Load an image and apply glitch effects to every third byte position.
    Inverts bytes at every third position for consistent visual effects.

    Args:
        image_path (str): Path to the image file

    Returns:
        Optional[Image.Image]: Glitched image or None if failed
    """
    try:
        image, pixel_data = load_and_preprocess_image(image_path)

        # Apply every-third-position glitch: invert bytes at every third position
        print("Applying every-third-position glitch effects...")
        glitched_count = 0

        for i in range(0, len(pixel_data), 3):  # Every third position
            original_value = pixel_data[i]
            # Invert all bits in the byte (bitwise NOT operation)
            pixel_data[i] = ~pixel_data[i] & 0xFF  # Keep within byte range
            new_value = pixel_data[i]

            # Debug output for first few changes
            if glitched_count < 5:
                print(f"Position {i}: {original_value} → {new_value} (binary: {format(original_value, '08b')} → {format(new_value, '08b')})")

            glitched_count += 1

        print(f"Glitched {glitched_count} bytes at every third position")

        # Create new image from modified pixel data
        width, height = image.size
        glitched_image = Image.frombytes('RGB', (width, height), bytes(pixel_data))

        print("Every-third-position glitch applied successfully!")
        return glitched_image

    except Exception as e:
        print(f"Error loading/glitching image: {e}")
        return None


def continuous_bit_stream_glitch(image_path: str, n: int) -> Optional[Image.Image]:
    """
    Load an image and apply continuous bit stream glitch effects to raw pixel data.

    Args:
        image_path (str): Path to the image file
        n (int): Interval for flipping bits

    Returns:
        Optional[Image.Image]: Glitched image or None if failed
    """
    try:
        image, pixel_data = load_and_preprocess_image(image_path, processing_level="bit")

        # Apply continuous bit stream glitch: flip every Nth bit across all data
        print("Applying continuous bit stream glitch effects...")
        bit_pos = 0
        for i in range(len(pixel_data)):
            if bit_pos % n == 0:  # Every Nth bit
                # Flip the bit: '0' becomes '1', '1' becomes '0'
                pixel_data[i] = 1 - pixel_data[i]
            bit_pos += 1

        # Convert back to bytes
        pixel_bytes = bytearray()
        for i in range(0, len(pixel_data), 8):
            byte_bits = pixel_data[i:i+8]
            pixel_bytes.append(sum([byte_bits[j] << (7 - j) for j in range(8)]))

        # Create new image from modified pixel data
        width, height = image.size
        glitched_image = Image.frombytes('RGB', (width, height), bytes(pixel_bytes))

        print("Continuous bit stream glitch applied successfully!")
        return glitched_image

    except Exception as e:
        print(f"Error loading/glitching image: {e}")
        return None


def bit_deletion_glitch(image_path: str, n: int) -> Optional[Image.Image]:
    """
    Load an image and apply bit deletion glitch effects to raw pixel data.

    Args:
        image_path (str): Path to the image file
        n (int): Interval for deleting bits

    Returns:
        Optional[Image.Image]: Glitched image or None if failed
    """
    try:
        image, pixel_data = load_and_preprocess_image(image_path, processing_level="bit")

        # Apply bit deletion glitch: delete every Nth bit and reconstruct smaller image
        print("Applying bit deletion glitch effects...")

        # Delete every Nth bit
        remaining_bits = []
        for i, bit in enumerate(pixel_data):
            if i % n != 0:  # Keep all bits except every Nth one
                remaining_bits.append(bit)

        print(f"Remaining bits after deletion: {len(remaining_bits)} (deleted {len(pixel_data) - len(remaining_bits)} bits)")

        # Pad to make it divisible by 8 (complete bytes)
        while len(remaining_bits) % 8 != 0:
            remaining_bits.append(0)

        # Convert back to bytes
        new_pixel_data = bytearray()
        for i in range(0, len(remaining_bits), 8):
            byte_bits = remaining_bits[i:i+8]
            new_pixel_data.append(sum([byte_bits[j] << (7 - j) for j in range(8)]))

        print(f"New pixel data size: {len(new_pixel_data)} bytes")

        # Calculate new dimensions based on the reduced data
        original_pixels = image.size[0] * image.size[1]
        new_total_bytes = len(new_pixel_data)
        new_total_pixels = new_total_bytes // 3  # 3 bytes per RGB pixel

        # Try to maintain aspect ratio
        aspect_ratio = image.size[0] / image.size[1]
        new_height = int((new_total_pixels / aspect_ratio) ** 0.5)
        new_width = int(new_total_pixels / new_height)

        # Ensure we don't exceed available data
        if new_width * new_height * 3 > len(new_pixel_data):
            new_width = new_height = int((new_total_pixels) ** 0.5)

        print(f"Original size: {image.size[0]}x{image.size[1]} ({original_pixels} pixels)")
        print(f"New size: {new_width}x{new_height} ({new_width * new_height} pixels)")

        # Truncate data to fit new dimensions
        required_bytes = new_width * new_height * 3
        if len(new_pixel_data) > required_bytes:
            new_pixel_data = new_pixel_data[:required_bytes]

        # Create new image from modified pixel data
        glitched_image = Image.frombytes('RGB', (new_width, new_height), bytes(new_pixel_data))

        print("Bit deletion glitch applied successfully!")
        return glitched_image

    except Exception as e:
        print(f"Error loading/glitching image: {e}")
        return None

def merge_on_bit_level(image_path_a: str, image_path_b: str) -> Optional[Image.Image]:
    """
    Merge two images at the bit level by alternating bits from each image.

    Args:
        image_path_a (str): Path to the first image file
        image_path_b (str): Path to the second image file

    Returns:
        Optional[Image.Image]: Merged image or None if failed
    """
    try:
        print(f"Loading first image from: {image_path_a}")
        print(f"Loading second image from: {image_path_b}")

        # Load and preprocess both images
        image_a, pixel_data_a = load_and_preprocess_image(image_path_a, processing_level="bit")
        image_b, pixel_data_b = load_and_preprocess_image(image_path_b, processing_level="bit")

        print(f"Image A size: {image_a.size}")
        print(f"Image B size: {image_b.size}")

        # Resize image B to match image A dimensions
        if image_a.size != image_b.size:
            print(f"Resizing image B from {image_b.size} to {image_a.size}")
            image_b = image_b.resize(image_a.size)
            # Reprocess image B after resizing
            pixel_bytes_b = image_b.tobytes()
            pixel_data_b = bytearray(pixel_bytes_b)

        print(f"Pixel data A size: {len(pixel_data_a)} bits")
        print(f"Pixel data B size: {len(pixel_data_b)} bits")

        # Merge bits from both images
        merged_bits = []
        min_length = min(len(pixel_data_a), len(pixel_data_b))

        for i in range(min_length):
            if i % 2 == 0:  # Even positions: take from image A
                merged_bits.append(pixel_data_a[i])
            else:  # Odd positions: take from image B
                merged_bits.append(pixel_data_b[i])

        print(f"Merged bits length: {len(merged_bits)}")

        # Pad to make it divisible by 8 (complete bytes)
        while len(merged_bits) % 8 != 0:
            merged_bits.append(0)

        # Convert back to bytes
        new_pixel_data = bytearray()
        for i in range(0, len(merged_bits), 8):
            byte_bits = merged_bits[i:i+8]
            new_pixel_data.append(sum([byte_bits[j] << (7 - j) for j in range(8)]))

        print(f"New pixel data size: {len(new_pixel_data)} bytes")

        # Use original image A dimensions since we merged at bit level
        width, height = image_a.size

        # Ensure we have enough data for the image
        required_bytes = width * height * 3
        if len(new_pixel_data) < required_bytes:
            # Pad with zeros if needed
            new_pixel_data.extend([0] * (required_bytes - len(new_pixel_data)))
        elif len(new_pixel_data) > required_bytes:
            # Truncate if too much data
            new_pixel_data = new_pixel_data[:required_bytes]

        # Create new image from modified pixel data
        glitched_image = Image.frombytes('RGB', (width, height), bytes(new_pixel_data))

        print("Bit merging applied successfully!")
        return glitched_image

    except Exception as e:
        print(f"Error merging images: {e}")
        return None

def image_merge(image_path_a: str, image_path_b: str) -> Optional[Image.Image]:
    """
    Merge two images at the pixel level by averaging the RGB values.

    Args:
        image_path_a (str): Path to the first image file
        image_path_b (str): Path to the second image file

    Returns:
        Optional[Image.Image]: Merged image or None if failed
    """
    try:
        # Check if files exist
        if not os.path.exists(image_path_a):
            raise FileNotFoundError(f"First image file not found: {image_path_a}")
        if not os.path.exists(image_path_b):
            raise FileNotFoundError(f"Second image file not found: {image_path_b}")

        image_a = Image.open(image_path_a)
        image_b = Image.open(image_path_b)

        # Convert to RGB if necessary
        if image_a.mode != 'RGB':
            image_a = image_a.convert('RGB')
        if image_b.mode != 'RGB':
            image_b = image_b.convert('RGB')

        print(f"Image A size: {image_a.size}")
        print(f"Image B size: {image_b.size}")

        # Merge images at the pixel level
        merged_image = Image.blend(image_a, image_b, 0.5)

        print("Pixel merging applied successfully!")
        return merged_image

    except Exception as e:
        print(f"Error merging images: {e}")
        return None

def px_merge(image_path_a: str, image_path_b: str) -> Optional[Image.Image]:
    """
    Merge two images at the pixel level by alternating between rgb pixel values.

    Args:
        image_path_a (str): Path to the first image file
        image_path_b (str): Path to the second image file

    Returns:
        Optional[Image.Image]: Merged image or None if failed
    """
    try:
        # Check if files exist
        if not os.path.exists(image_path_a):
            raise FileNotFoundError(f"First image file not found: {image_path_a}")
        if not os.path.exists(image_path_b):
            raise FileNotFoundError(f"Second image file not found: {image_path_b}")

        image_a = Image.open(image_path_a)
        image_b = Image.open(image_path_b)

        # Convert to RGB if necessary
        if image_a.mode != 'RGB':
            image_a = image_a.convert('RGB')
        if image_b.mode != 'RGB':
            image_b = image_b.convert('RGB')

        print(f"Image A size: {image_a.size}")
        print(f"Image B size: {image_b.size}")

        # Resize image B to match image A dimensions
        if image_a.size != image_b.size:
            print(f"Resizing image B from {image_b.size} to {image_a.size}")
            image_b = image_b.resize(image_a.size)

        # Get raw pixel data as bytes
        pixel_bytes_a = image_a.tobytes()
        pixel_bytes_b = image_b.tobytes()
        print(f"Pixel data A size: {len(pixel_bytes_a)} bytes")
        print(f"Pixel data B size: {len(pixel_bytes_b)} bytes")


        # Convert bytes to a mutable bytearray for bit manipulation
        pixel_data_a = bytearray(pixel_bytes_a)
        pixel_data_b = bytearray(pixel_bytes_b)
        print('pixel_data_a length', len(pixel_data_a))
        print('pixel_data_a[0]', pixel_data_a[0])
        print('pixel_data_a[1]', pixel_data_a[1])
        print('pixel_data_a[2]', pixel_data_a[2])
        print('pixel_data_a[3]', pixel_data_a[3])

        merged_px = []
        for i in range(len(pixel_data_a)):
            if i % 3 == 0:
                merged_px.append(pixel_data_a[i])
            elif i % 3 == 1:
                merged_px.append(pixel_data_b[i])
            elif i % 3 == 2:
                merged_px.append(pixel_data_a[i])

        print('merged_px[0]', merged_px[0])
        print('merged_px[1]', merged_px[1])
        print('merged_px[2]', merged_px[2])
        print('merged_px[3]', merged_px[3])

        # Create new image from modified pixel data
        glitched_image = Image.frombytes('RGB', image_a.size, bytes(merged_px))

        print("Pixel merging applied successfully!")
        return glitched_image

    except Exception as e:
        print(f"Error merging images: {e}")
        return None
