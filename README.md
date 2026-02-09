# Air Writing System

A real-time hand gesture recognition system that allows users to write and erase in the air using computer vision and AI.

## ✨ Features

- ✍️ Write in the air using index finger
- 🧹 Erase specific areas with 2 fingers
- 🗑️ Clear entire canvas with 4 fingers
- 📝 Convert drawing to text display
- 🎨 Visual feedback and instructions
- 🖥️ Clean modular architecture

## 📁 Project Structure

```
air-writing-system/
├── backend/                    # Backend processing modules
│   ├── air_writing.py         # Core air writing logic & gesture detection
│   ├── camera_handler.py      # Camera management
│   ├── gesture_processor.py   # Gesture recognition & action coordination
│   └── text_recognizer.py     # Text display in professional font
├── frontend/                   # Frontend display modules
│   └── display_manager.py     # UI and visualization
├── main.py                     # Main application entry point
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

## 🔧 Requirements

### Hardware
- Laptop/PC with webcam
- Minimum 4GB RAM
- Windows/Linux/Mac OS

### Software
- Python 3.8 or above
- OpenCV
- MediaPipe
- NumPy

## 📦 Installation

1. Clone or download this project

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install opencv-python==4.8.1.78
pip install mediapipe==0.10.8
pip install numpy==1.24.3
```

## 🚀 Usage

Run the main application:
```bash
python main.py
```

### 🖐️ Hand Gestures

| Gesture | Fingers | Action |
|---------|---------|--------|
| ☝️ **Write** | 1 finger (index) | Draw in the air with green pen |
| ✌️ **Erase** | 2 fingers (index + middle) | Erase specific areas (red circle) |
| 🖐️ **Clear All** | 4 fingers (all except thumb) | Clear entire canvas |
| 🖐️ **Convert** | 5 fingers (all fingers) | Convert to text (prompts for input) |

### ⌨️ Keyboard Controls

| Key | Action |
|-----|--------|
| **'t'** | Type text to display on screen |
| **'r'** | Clear displayed text |
| **'q'** | Quit application |

## 🎯 How It Works

### Step 1: Camera Initialization
The system starts by opening the webcam using OpenCV and captures video frames in real-time.

### Step 2: Hand Detection
MediaPipe detects hands in each frame and identifies 21 landmark points (fingers, joints, palm).

### Step 3: Finger Tracking
The system tracks finger positions to enable different modes:
- 1 finger → Writing mode
- 2 fingers → Eraser mode
- 4 fingers → Clear all
- 5 fingers → Convert to text

### Step 4: Gesture Recognition
Specific hand gestures are recognized by analyzing finger positions and states.

### Step 5: Drawing on Canvas
Lines are drawn between previous and current finger positions, creating a virtual pen effect.

### Step 6: Real-Time Processing
The system continuously processes frames in a loop: detect → track → recognize → draw.

### Step 7: Display Output
The final output shows live camera feed with hand landmarks, virtual writing, and optional text overlay.

## 🛠️ Technical Details

### Technologies Used

**Programming Language:**
- Python 3.10

**Computer Vision & AI:**
- **OpenCV** - Camera capture, image processing, drawing operations
- **MediaPipe** - Hand detection, 21 landmark tracking, gesture recognition
- **NumPy** - Array operations, canvas creation

**Architecture:**
- Modular design with backend/frontend separation
- Object-oriented programming
- Real-time processing loop
- Event-driven gesture actions

### Backend Components

**air_writing.py**
- Hand detection using MediaPipe
- Finger position tracking
- Gesture recognition logic (1, 2, 4, 5 fingers)
- Canvas drawing and erasing operations

**camera_handler.py**
- Webcam initialization
- Frame capture and processing
- Camera resource management

**gesture_processor.py**
- Gesture interpretation
- Drawing/erasing state management
- Action coordination

**text_recognizer.py**
- Text display in professional font (FONT_HERSHEY_TRIPLEX)
- Semi-transparent background
- Automatic text wrapping

### Frontend Components

**display_manager.py**
- UI rendering
- Visual feedback (pen indicator, eraser circle)
- Instructions display
- Frame composition and overlay

## 🎨 Applications

- 📚 Smart classrooms and presentations
- ♿ Accessibility for disabled users
- 🎨 Digital art and design
- 🎮 Touchless gaming interfaces
- 🏥 Sterile environment interactions
- 📊 Interactive demonstrations

## 🐛 Troubleshooting

**Camera not opening:**
- Check if webcam is connected
- Try changing camera index in `CameraHandler(camera_index=0)`
- Test with: `python -c "import cv2; print(cv2.VideoCapture(0).isOpened())"`

**Poor hand detection:**
- Ensure good lighting conditions
- Keep hand within camera frame
- Adjust detection confidence in `air_writing.py`

**MediaPipe error:**
```bash
pip uninstall mediapipe -y
pip install mediapipe==0.10.8
```

**Lag or slow performance:**
- Close other applications
- Reduce frame resolution
- Check system resources

**Import errors:**
```bash
python test_imports.py
```

## 🚀 Future Enhancements

- [ ] Multiple pen colors
- [ ] Save drawings as images
- [ ] Real OCR text recognition from air writing
- [ ] Multi-hand support
- [ ] Custom gesture configuration
- [ ] Drawing shapes (circle, rectangle, line)
- [ ] Undo/Redo functionality

## 📝 Development Steps

1. ✅ Problem analysis and planning
2. ✅ Environment setup (Python, OpenCV, MediaPipe)
3. ✅ Camera initialization and testing
4. ✅ Hand detection implementation
5. ✅ Finger tracking for writing
6. ✅ Gesture recognition for erasing
7. ✅ Virtual canvas creation
8. ✅ Real-time processing loop
9. ✅ UI enhancement with multiple gestures
10. ✅ Text display feature
11. ✅ Testing and optimization
12. ✅ Documentation

## 📄 License

This project is for educational purposes.

## 👨‍💻 Author

Developed as part of Computer Vision and AI project demonstration.

---

**Quick Start Command:**
```bash
python main.py
```

**Enjoy writing in the air! ✨**
