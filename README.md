# Finger Counter with OpenCV

A real-time finger counting application using OpenCV and MediaPipe that recognizes pointing fingers and displays corresponding number images.

## Features

- Real-time hand detection and tracking
- Counts fingers from 1 to 10 (supports both hands)
- Displays colorful number images for each count
- Works with left and right hands
- Mirror view for natural interaction

## Requirements

Install the required packages:

```bash
pip install opencv-python mediapipe numpy
```

## How to Run

1. Make sure your webcam is connected
2. Run the main application:

```bash
python techbharat.py
```

3. Show your fingers to the camera:
   - The app will detect your hands and count the raised fingers
   - A corresponding number image (1-10) will be displayed in a separate window
   - Press 'q' to quit the application

## Project Structure

```
Monkey oPENCV/
├── techbharat.py              # Main finger counting application
├── create_number_images.py    # Script to generate number images
├── number_images/             # Folder containing images for numbers 1-10
│   ├── 1.png
│   ├── 2.png
│   ├── ...
│   └── 10.png
└── README.md                  # This file
```

## How It Works

1. **Hand Detection**: Uses MediaPipe Hands to detect and track hand landmarks
2. **Finger Counting**:
   - Detects 21 landmarks per hand
   - Determines if each finger is raised based on landmark positions
   - Handles both left and right hands correctly
3. **Image Display**: Shows a colorful number image corresponding to the total finger count

## Tips for Best Results

- Use good lighting conditions
- Keep hands clearly visible to the camera
- Show fingers clearly with good contrast from the background
- Works best at arm's length from the camera

## Customization

You can customize the number images by:
1. Creating your own images (300x300 pixels recommended)
2. Naming them 1.png through 10.png
3. Placing them in the `number_images` folder

## Troubleshooting

- **Camera not detected**: Make sure your webcam is connected and not being used by another application
- **Import errors**: Install required packages using pip
- **Poor detection**: Improve lighting or adjust camera position

Enjoy counting your fingers!
