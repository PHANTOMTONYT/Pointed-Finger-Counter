import cv2
import numpy as np
import os

def create_number_images():
    """Create colorful number images for 1-10"""

    # Create the directory if it doesn't exist
    output_dir = "number_images"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Color scheme for each number (BGR format)
    colors = [
        (0, 0, 255),      # 1 - Red
        (0, 165, 255),    # 2 - Orange
        (0, 255, 255),    # 3 - Yellow
        (0, 255, 0),      # 4 - Green
        (255, 0, 0),      # 5 - Blue
        (255, 0, 130),    # 6 - Purple
        (255, 192, 203),  # 7 - Pink
        (0, 255, 255),    # 8 - Cyan
        (128, 0, 128),    # 9 - Dark Purple
        (0, 215, 255)     # 10 - Gold
    ]

    for i in range(1, 11):
        # Create a white background
        img = np.ones((300, 300, 3), dtype=np.uint8) * 255

        # Add a colored border
        cv2.rectangle(img, (10, 10), (290, 290), colors[i-1], 15)

        # Add the number in the center
        font = cv2.FONT_HERSHEY_SIMPLEX
        text = str(i)
        font_scale = 8 if i < 10 else 6  # Smaller font for number 10
        thickness = 15

        # Get text size to center it
        text_size = cv2.getTextSize(text, font, font_scale, thickness)[0]
        text_x = (300 - text_size[0]) // 2
        text_y = (300 + text_size[1]) // 2

        # Draw the number with shadow effect
        cv2.putText(img, text, (text_x + 5, text_y + 5), font, font_scale, (200, 200, 200), thickness)
        cv2.putText(img, text, (text_x, text_y), font, font_scale, colors[i-1], thickness)

        # Add a title at the top
        title_font_scale = 0.8
        title_thickness = 2
        title = f"Number {i}"
        title_size = cv2.getTextSize(title, font, title_font_scale, title_thickness)[0]
        title_x = (300 - title_size[0]) // 2
        cv2.putText(img, title, (title_x, 40), font, title_font_scale, (50, 50, 50), title_thickness)

        # Add finger emoji representation at the bottom
        finger_text = "👆" * min(i, 5)  # Show up to 5 finger emojis per line
        bottom_text = f"{'☝' * min(i, 10)}"

        # Save the image
        filename = os.path.join(output_dir, f"{i}.png")
        cv2.imwrite(filename, img)
        print(f"Created: {filename}")

    print(f"\nSuccessfully created {10} number images in '{output_dir}' folder!")

if __name__ == "__main__":
    try:
        create_number_images()
    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure you have installed opencv-python and numpy:")
        print("pip install opencv-python numpy")
