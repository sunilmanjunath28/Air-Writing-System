"""
Air Writing System - Main Application
Entry point for the air writing system
"""

import sys
import cv2
from backend.camera_handler import CameraHandler
from backend.air_writing import AirWritingSystem
from backend.gesture_processor import GestureProcessor
from backend.text_recognizer import TextRecognizer
from frontend.display_manager import DisplayManager

def main():
    """Main application loop"""
    print("=" * 50)
    print("Air Writing System - Starting...")
    print("=" * 50)
    
    # Initialize components
    camera = CameraHandler()
    air_writing = AirWritingSystem()
    gesture_processor = GestureProcessor(air_writing)
    text_recognizer = TextRecognizer()
    display = DisplayManager()
    
    try:
        # Start camera
        print("Initializing camera...")
        camera.start()
        width, height = camera.get_frame_dimensions()
        print(f"Camera initialized: {width}x{height}")
        
        # Initialize canvas
        air_writing.initialize_canvas(width, height)
        print("Canvas created")
        
        # Create display window
        display.create_window()
        print("Display window created")
        print("\nSystem ready! Use your hand gestures to write in the air.")
        print("Press 'q' to quit\n")
        
        # Main processing loop
        while True:
            # Capture frame
            ret, frame = camera.read_frame()
            if not ret:
                print("Failed to read frame")
                break
            
            # Detect hand
            results = air_writing.detect_hand(frame)
            
            action = "IDLE"
            position = None
            
            # Process gestures
            if results.multi_hand_landmarks:
                hand_landmarks = results.multi_hand_landmarks[0]
                
                # Draw landmarks
                display.draw_landmarks(
                    frame, 
                    hand_landmarks, 
                    air_writing.mp_hands, 
                    air_writing.mp_draw
                )
                
                # Process gestures
                action, position = gesture_processor.process_gestures(
                    hand_landmarks, 
                    frame.shape
                )
                
                # Handle convert to text action
                if action == "CONVERT" and not text_recognizer.show_text:
                    print("\n" + "="*50)
                    print("✓ CONVERTING TO TEXT")
                    print("="*50)
                    user_text = input("Enter text to display: ")
                    if user_text.strip():
                        text_recognizer.set_recognized_text(user_text)
                        print(f"✓ Text converted: {user_text}")
                    else:
                        print("✗ No text entered")
                    print("="*50 + "\n")
                
                # Handle clear all action
                if action == "CLEAR_ALL":
                    print("✓ Canvas cleared!")
            else:
                # No hand detected, reset position
                air_writing.reset_position()
            
            # Combine frame with canvas
            combined_frame = display.combine_frame_and_canvas(frame, air_writing.canvas)
            
            # Draw recognized text on frame
            combined_frame = text_recognizer.draw_text_on_frame(combined_frame)
            
            # Draw UI elements
            display.draw_instructions(combined_frame)
            display.draw_status(combined_frame, action, position)
            
            # Show frame
            display.show_frame(combined_frame)
            
            # Check for exit or text conversion
            key_action = display.check_key_press()
            if key_action == 'quit':
                print("\nExiting...")
                break
            elif key_action == 'type':
                # User pressed 't' to type text
                print("\n" + "="*50)
                print("TEXT INPUT MODE")
                print("="*50)
                user_text = input("Enter text to display: ")
                if user_text.strip():
                    text_recognizer.set_recognized_text(user_text)
                    print(f"✓ Text set: {user_text}")
                else:
                    print("✗ No text entered")
                print("="*50 + "\n")
            elif key_action == 'clear_text':
                # User pressed 'r' to clear text
                text_recognizer.clear_text()
                print("✓ Text cleared")
    
    except Exception as e:
        print(f"Error: {e}")
        return 1
    
    finally:
        # Cleanup
        print("Cleaning up resources...")
        camera.release()
        air_writing.release()
        display.cleanup()
        print("System stopped successfully")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
