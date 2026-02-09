"""
Display Manager - Frontend
Manages UI display and visual feedback
"""

import cv2
import numpy as np

class DisplayManager:
    def __init__(self):
        self.window_name = "Air Writing System"
        self.show_landmarks = True
        self.show_instructions = True
        
    def create_window(self):
        """Create display window"""
        cv2.namedWindow(self.window_name, cv2.WINDOW_NORMAL)
    
    def draw_landmarks(self, frame, hand_landmarks, mp_hands, mp_draw):
        """Draw hand landmarks on frame"""
        if self.show_landmarks and hand_landmarks:
            mp_draw.draw_landmarks(
                frame, 
                hand_landmarks, 
                mp_hands.HAND_CONNECTIONS
            )
    
    def draw_instructions(self, frame):
        """Draw instructions on frame"""
        if self.show_instructions:
            instructions = [
                "Air Writing System",
                "1 finger: Write | 2 fingers: Erase",
                "4 fingers: Clear All | 5 fingers: Convert to Text",
                "Press 't': Type | 'r': Clear text | 'q': Quit"
            ]
            
            y_offset = 30
            for i, text in enumerate(instructions):
                color = (255, 255, 255) if i == 0 else (0, 255, 255)
                thickness = 2 if i == 0 else 1
                cv2.putText(frame, text, (10, y_offset + i * 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, thickness)
    
    def draw_status(self, frame, action, position=None):
        """Draw current action status"""
        if action == "WRITE":
            color = (0, 255, 0)
        elif action == "ERASE":
            color = (0, 0, 255)
        elif action in ["CLEAR_ALL", "CLEAR_ALL_HOLD"]:
            color = (255, 0, 255)
        elif action in ["CONVERT", "CONVERT_HOLD"]:
            color = (0, 255, 255)
        else:
            color = (255, 255, 255)
        
        # Simplify action name for display
        display_action = action.replace("_HOLD", "").replace("_", " ")
        status_text = f"Status: {display_action}"
        cv2.putText(frame, status_text, (10, frame.shape[0] - 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
        
        # Draw finger position indicator
        if position and action == "WRITE":
            cv2.circle(frame, position, 10, (0, 255, 0), -1)
        
        # Draw eraser indicator
        if position and action == "ERASE":
            cv2.circle(frame, position, 30, (0, 0, 255), 2)
    
    def combine_frame_and_canvas(self, frame, canvas):
        """Overlay canvas on frame"""
        # Create mask where canvas has drawing
        gray_canvas = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
        _, mask = cv2.threshold(gray_canvas, 1, 255, cv2.THRESH_BINARY)
        mask_inv = cv2.bitwise_not(mask)
        
        # Remove drawing area from frame
        frame_bg = cv2.bitwise_and(frame, frame, mask=mask_inv)
        
        # Extract drawing from canvas
        canvas_fg = cv2.bitwise_and(canvas, canvas, mask=mask)
        
        # Combine frame and canvas
        combined = cv2.add(frame_bg, canvas_fg)
        return combined
    
    def show_frame(self, frame):
        """Display frame"""
        cv2.imshow(self.window_name, frame)
    
    def check_exit(self):
        """Check if user wants to exit"""
        key = cv2.waitKey(1) & 0xFF
        return key == ord('q')
    
    def check_key_press(self):
        """Check for various key presses"""
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q'):
            return 'quit'
        elif key == ord('c'):
            return 'convert'
        elif key == ord('t'):
            return 'type'
        elif key == ord('r'):
            return 'clear_text'
        
        return None
    
    def cleanup(self):
        """Close all windows"""
        cv2.destroyAllWindows()
