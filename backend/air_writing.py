"""
Air Writing System - Backend
Real-time hand gesture recognition for air writing and erasing
"""

import cv2
try:
    import mediapipe as mp
    from mediapipe.tasks import python
    from mediapipe.tasks.python import vision
    USE_NEW_API = True
except (ImportError, AttributeError):
    import mediapipe as mp
    USE_NEW_API = False
import numpy as np

class AirWritingSystem:
    def __init__(self):
        # Initialize MediaPipe Hands
        try:
            self.mp_hands = mp.solutions.hands
            self.hands = self.mp_hands.Hands(
                min_detection_confidence=0.7,
                min_tracking_confidence=0.7,
                max_num_hands=1
            )
            self.mp_draw = mp.solutions.drawing_utils
        except AttributeError:
            # Fallback for newer MediaPipe versions
            raise Exception("MediaPipe version incompatible. Please install: pip install mediapipe==0.10.8")
        
        # Canvas for drawing
        self.canvas = None
        self.prev_x, self.prev_y = None, None
        self.prev_erase_x, self.prev_erase_y = None, None
        
        # Drawing settings
        self.pen_color = (0, 255, 0)  # Green
        self.pen_thickness = 5
        self.eraser_size = 30  # Eraser circle radius
        
    def initialize_canvas(self, width, height):
        """Create blank canvas for drawing"""
        self.canvas = np.zeros((height, width, 3), dtype=np.uint8)
        
    def detect_hand(self, frame):
        """Detect hand landmarks using MediaPipe"""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        return results
    
    def get_finger_position(self, hand_landmarks, frame_shape):
        """Get index finger tip position"""
        h, w, _ = frame_shape
        index_finger_tip = hand_landmarks.landmark[8]  # Index finger tip
        x = int(index_finger_tip.x * w)
        y = int(index_finger_tip.y * h)
        return x, y
    
    def is_writing_gesture(self, hand_landmarks):
        """Check if index finger is raised for writing"""
        # Index finger tip (8) should be above index finger PIP (6)
        index_tip = hand_landmarks.landmark[8].y
        index_pip = hand_landmarks.landmark[6].y
        
        # Middle finger should be down
        middle_tip = hand_landmarks.landmark[12].y
        middle_pip = hand_landmarks.landmark[10].y
        
        return index_tip < index_pip and middle_tip > middle_pip
    
    def is_erase_gesture(self, hand_landmarks):
        """Check if 2 fingers (index and middle) are up for erasing"""
        # Index finger tip (8) should be above index finger PIP (6)
        index_tip = hand_landmarks.landmark[8].y
        index_pip = hand_landmarks.landmark[6].y
        index_up = index_tip < index_pip
        
        # Middle finger tip (12) should be above middle finger PIP (10)
        middle_tip = hand_landmarks.landmark[12].y
        middle_pip = hand_landmarks.landmark[10].y
        middle_up = middle_tip < middle_pip
        
        # Ring finger should be down
        ring_tip = hand_landmarks.landmark[16].y
        ring_pip = hand_landmarks.landmark[14].y
        ring_down = ring_tip > ring_pip
        
        # Pinky finger should be down
        pinky_tip = hand_landmarks.landmark[20].y
        pinky_pip = hand_landmarks.landmark[18].y
        pinky_down = pinky_tip > pinky_pip
        
        # Two fingers up (index and middle), others down
        return index_up and middle_up and ring_down and pinky_down
    
    def is_clear_all_gesture(self, hand_landmarks):
        """Check if 4 fingers are up for clearing all"""
        # Index finger up
        index_tip = hand_landmarks.landmark[8].y
        index_pip = hand_landmarks.landmark[6].y
        index_up = index_tip < index_pip
        
        # Middle finger up
        middle_tip = hand_landmarks.landmark[12].y
        middle_pip = hand_landmarks.landmark[10].y
        middle_up = middle_tip < middle_pip
        
        # Ring finger up
        ring_tip = hand_landmarks.landmark[16].y
        ring_pip = hand_landmarks.landmark[14].y
        ring_up = ring_tip < ring_pip
        
        # Pinky finger up
        pinky_tip = hand_landmarks.landmark[20].y
        pinky_pip = hand_landmarks.landmark[18].y
        pinky_up = pinky_tip < pinky_pip
        
        # Four fingers up (excluding thumb)
        return index_up and middle_up and ring_up and pinky_up
    
    def is_convert_to_text_gesture(self, hand_landmarks):
        """Check if all 5 fingers are up for converting to text"""
        fingers_up = 0
        
        # Check all four fingers
        finger_tips = [8, 12, 16, 20]
        finger_pips = [6, 10, 14, 18]
        
        for tip, pip in zip(finger_tips, finger_pips):
            if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[pip].y:
                fingers_up += 1
        
        # Check thumb (horizontal check for thumb)
        thumb_tip = hand_landmarks.landmark[4].x
        thumb_ip = hand_landmarks.landmark[3].x
        
        # For right hand, thumb tip should be to the left of thumb IP
        # For left hand, thumb tip should be to the right of thumb IP
        thumb_up = abs(thumb_tip - thumb_ip) > 0.05
        
        return fingers_up == 4 and thumb_up
    
    def draw_on_canvas(self, x, y):
        """Draw line on canvas"""
        if self.prev_x is not None and self.prev_y is not None:
            cv2.line(self.canvas, (self.prev_x, self.prev_y), (x, y), 
                    self.pen_color, self.pen_thickness)
        self.prev_x, self.prev_y = x, y
    
    def erase_on_canvas(self, x, y):
        """Erase at specific position on canvas"""
        if self.prev_erase_x is not None and self.prev_erase_y is not None:
            # Draw black line to erase (since canvas background is black)
            cv2.line(self.canvas, (self.prev_erase_x, self.prev_erase_y), (x, y), 
                    (0, 0, 0), self.eraser_size)
        # Draw black circle at current position
        cv2.circle(self.canvas, (x, y), self.eraser_size // 2, (0, 0, 0), -1)
        self.prev_erase_x, self.prev_erase_y = x, y
    
    def reset_eraser_position(self):
        """Reset eraser position"""
        self.prev_erase_x, self.prev_erase_y = None, None
    
    def clear_canvas(self):
        """Clear the entire canvas"""
        if self.canvas is not None:
            self.canvas = np.zeros_like(self.canvas)
        self.prev_x, self.prev_y = None, None
        self.prev_erase_x, self.prev_erase_y = None, None
    
    def reset_position(self):
        """Reset previous position"""
        self.prev_x, self.prev_y = None, None
        self.prev_erase_x, self.prev_erase_y = None, None
    
    def release(self):
        """Release resources"""
        self.hands.close()
