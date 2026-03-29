from PIL import Image, ImageDraw, ImageFont
import textwrap

def text_to_image(
    text: str,
    output_path: str,
    font_path: str = None,
    font_size: int = 24,
    image_size: tuple[int, int] = (800, 600),
    bg_color: tuple[int, int, int] = (255, 255, 255),
    text_color: tuple[int, int, int] = (0, 0, 0),
    wrap_width: int = 70,
    line_spacing: int = 5
):
    """
    Generates a simple image with text starting from the top-left.
    """
    # Create a blank image
    image = Image.new("RGB", image_size, bg_color)
    draw = ImageDraw.Draw(image)

    # Load the font
    try:
        # Use a provided TrueType font
        font = ImageFont.truetype(font_path, font_size)
    except (IOError, TypeError):
        # Use the default font if the provided one fails or is not specified
        print(f"Font not found or invalid. Using default font.")
        font = ImageFont.load_default()

    # --- Draw text on the image ---
    margin = 20
    y_position = 20
    
    # Wrap text and draw line by line
    for line in textwrap.wrap(text, width=wrap_width):
        # Draw the line of text
        draw.text((margin, y_position), line, font=font, fill=text_color)
        
        # Get the height of the line of text to correctly space the next line
        # We use textbbox which is the modern, correct way to get text size
        line_height = draw.textbbox((margin, y_position), line, font=font)[3] - y_position
        
        # Move y_position down for the next line
        y_position += line_height + line_spacing

    # Save the final image
    image.save(output_path)
    print(f"Image saved to {output_path}")


# --- Example Usage ---
sample_text = (
    "Hello, World! This is a simple and correct script to convert text to an image. "
    "It wraps long lines of text automatically and starts drawing from the top-left corner."
)


text_to_image(sample_text, "output_simple.png")

