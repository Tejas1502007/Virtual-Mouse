# Simple Virtual Mouse

A simplified computer vision-based virtual mouse with intuitive hand gestures.

## Features

- **Simple Gestures**:
  - Move cursor with your index finger
  - Right-click by bringing index and middle fingers together (clicking motion)
  - Left-click with index and middle fingers apart (peace sign)

- **Additional Features**:
  - Simple and easy to use
  - Minimal interface
  - Lightweight implementation

## Requirements

- Python 3.6+
- OpenCV
- MediaPipe
- PyAutoGUI
- NumPy

## Installation

1. Clone this repository or download the files
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the main script:
   ```
   python main.py
   ```

2. Use these gestures:

   | Action | Gesture | Description |
   |--------|---------|-------------|
   | Move cursor | Point index finger | Always active when hand is detected |
   | Right click | Clicking motion | Bring index and middle fingers together |
   | Left click | Peace sign | Show index and middle fingers apart (V sign) |

3. Keyboard controls:
   - Press 'q' to quit the application

## Troubleshooting

- **Camera Not Found**: The program will try multiple camera indices (0-2). If none work, check your camera connection
- **Poor Detection**: Make sure you have adequate lighting and your hand is clearly visible

## Tips for Best Performance

- Use the application in a well-lit environment
- Position your hand about 1-2 feet from the camera
- Keep your hand movements steady and deliberate
- For right-click: Bring your index and middle fingers close together (distance < 30)
- For left-click: Keep your index and middle fingers apart (distance > 70)
- Watch the distance indicator on screen to help with click gestures

## License

This project is open source and available for personal and educational use.