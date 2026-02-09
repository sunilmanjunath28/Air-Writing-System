"""
Gesture Processor - Backend
Processes hand gestures and manages drawing logic
"""

class GestureProcessor:
    def __init__(self, air_writing_system):
        self.system = air_writing_system
        self.is_drawing = False
        self.is_erasing = False
        self.clear_all_triggered = False
        self.convert_triggered = False
        
    def process_gestures(self, hand_landmarks, frame_shape):
        """Process hand gestures and perform actions"""
        action = None
        position = None
        
        # Check for convert to text gesture (5 fingers)
        if self.system.is_convert_to_text_gesture(hand_landmarks):
            if not self.convert_triggered:
                self.convert_triggered = True
                action = "CONVERT"
            else:
                action = "CONVERT_HOLD"
            self.is_drawing = False
            self.is_erasing = False
            self.clear_all_triggered = False
        
        # Check for clear all gesture (4 fingers)
        elif self.system.is_clear_all_gesture(hand_landmarks):
            if not self.clear_all_triggered:
                self.system.clear_canvas()
                self.clear_all_triggered = True
                action = "CLEAR_ALL"
            else:
                action = "CLEAR_ALL_HOLD"
            self.is_drawing = False
            self.is_erasing = False
            self.convert_triggered = False
        
        # Check for erase gesture (2 fingers)
        elif self.system.is_erase_gesture(hand_landmarks):
            # Get middle finger position for eraser
            h, w, _ = frame_shape
            middle_finger_tip = hand_landmarks.landmark[12]  # Middle finger tip
            x = int(middle_finger_tip.x * w)
            y = int(middle_finger_tip.y * h)
            
            self.system.erase_on_canvas(x, y)
            self.is_erasing = True
            self.is_drawing = False
            self.clear_all_triggered = False
            self.convert_triggered = False
            action = "ERASE"
            position = (x, y)
        
        # Check for writing gesture (1 finger)
        elif self.system.is_writing_gesture(hand_landmarks):
            x, y = self.system.get_finger_position(hand_landmarks, frame_shape)
            self.system.draw_on_canvas(x, y)
            self.is_drawing = True
            self.is_erasing = False
            self.clear_all_triggered = False
            self.convert_triggered = False
            action = "WRITE"
            position = (x, y)
        
        # No gesture detected
        else:
            if self.is_drawing:
                self.system.reset_position()
                self.is_drawing = False
            if self.is_erasing:
                self.system.reset_eraser_position()
                self.is_erasing = False
            self.clear_all_triggered = False
            self.convert_triggered = False
            action = "IDLE"
        
        return action, position

