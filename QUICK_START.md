# 🚀 Quick Start Guide - Air Writing System

## Installation (One-Time Setup)

```bash
pip install opencv-python==4.8.1.78 mediapipe==0.10.8 numpy==1.24.3
```

## Run the Application

```bash
python main.py
```

## Gestures Cheat Sheet

| Gesture | What to Do | Result |
|---------|-----------|--------|
| ☝️ | Raise **1 finger** (index) | **Write** in green |
| ✌️ | Raise **2 fingers** (index + middle) | **Erase** where you move |
| 🖐️ | Raise **4 fingers** (all except thumb) | **Clear** entire canvas |
| 🖐️ | Raise **5 fingers** (all fingers) | **Convert** to text |

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `t` | Type text to display |
| `r` | Clear text |
| `q` | Quit |

## Tips for Best Results

1. **Good Lighting** - Make sure your room is well-lit
2. **Plain Background** - Stand in front of a plain wall
3. **Hand Position** - Keep your hand within the camera frame
4. **Smooth Movements** - Move your finger slowly for better lines
5. **Clear Gestures** - Make distinct finger positions

## Common Issues & Solutions

### Camera not working?
```bash
# Test camera
python -c "import cv2; print(cv2.VideoCapture(0).isOpened())"
```

### MediaPipe error?
```bash
pip uninstall mediapipe -y
pip install mediapipe==0.10.8
```

### Test all imports?
```bash
python test_imports.py
```

## Example Workflow

1. **Start** → Run `python main.py`
2. **Write** → Raise 1 finger and draw
3. **Erase mistakes** → Raise 2 fingers and move over errors
4. **Clear all** → Raise 4 fingers
5. **Add text** → Press `t` and type your text
6. **Quit** → Press `q`

---

**That's it! Start writing in the air! ✨**
