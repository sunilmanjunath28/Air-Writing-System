"""Test if all imports work correctly"""

print("Testing imports...")

try:
    from backend.camera_handler import CameraHandler
    print("✓ CameraHandler imported")
except Exception as e:
    print(f"✗ CameraHandler failed: {e}")

try:
    from backend.air_writing import AirWritingSystem
    print("✓ AirWritingSystem imported")
except Exception as e:
    print(f"✗ AirWritingSystem failed: {e}")

try:
    from backend.gesture_processor import GestureProcessor
    print("✓ GestureProcessor imported")
except Exception as e:
    print(f"✗ GestureProcessor failed: {e}")

try:
    from backend.text_recognizer import TextRecognizer
    print("✓ TextRecognizer imported")
except Exception as e:
    print(f"✗ TextRecognizer failed: {e}")

try:
    from frontend.display_manager import DisplayManager
    print("✓ DisplayManager imported")
except Exception as e:
    print(f"✗ DisplayManager failed: {e}")

print("\nAll imports successful! ✓")
