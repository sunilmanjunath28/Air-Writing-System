"""
Text Recognizer - Backend
Displays text on screen in professional font
"""

import cv2
import numpy as np

class TextRecognizer:
    def __init__(self):
        self.recognized_text = ""
        # Using FONT_HERSHEY_TRIPLEX which looks more like Times New Roman
        self.font = cv2.FONT_HERSHEY_TRIPLEX
        self.font_scale = 1.2
        self.font_thickness = 2
        self.font_color = (255, 255, 255)  # White color
        self.text_bg_color = (0, 0, 0)  # Black background
        self.show_text = False
        
    def set_recognized_text(self, text):
        """Set the recognized text manually"""
        self.recognized_text = text
        self.show_text = True
    
    def draw_text_on_frame(self, frame):
        """Draw recognized text on frame in Times New Roman style"""
        if not self.show_text or not self.recognized_text:
            return frame
        
        # Create a semi-transparent overlay for text background
        overlay = frame.copy()
        
        # Calculate text size and position
        padding = 20
        line_height = 45
        
        # Split text into lines
        words = self.recognized_text.split()
        lines = []
        current_line = ""
        max_width = frame.shape[1] - (padding * 4)
        
        for word in words:
            test_line = current_line + " " + word if current_line else word
            (text_width, text_height), _ = cv2.getTextSize(
                test_line, self.font, self.font_scale, self.font_thickness
            )
            
            if text_width <= max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        
        if current_line:
            lines.append(current_line)
        
        # Calculate background rectangle
        total_height = len(lines) * line_height + padding * 2
        bg_y1 = 150
        bg_y2 = bg_y1 + total_height
        
        # Draw semi-transparent background
        cv2.rectangle(overlay, (padding, bg_y1), 
                     (frame.shape[1] - padding, bg_y2), 
                     (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Draw border
        cv2.rectangle(frame, (padding, bg_y1), 
                     (frame.shape[1] - padding, bg_y2), 
                     (255, 255, 255), 2)
        
        # Draw each line of text
        y_offset = bg_y1 + padding + 30
        for line in lines:
            cv2.putText(frame, line, (padding * 2, y_offset), 
                       self.font, self.font_scale, self.font_color, 
                       self.font_thickness, cv2.LINE_AA)
            y_offset += line_height
        
        return frame
    
    def toggle_text_display(self):
        """Toggle text display on/off"""
        self.show_text = not self.show_text
    
    def clear_text(self):
        """Clear recognized text"""
        self.recognized_text = ""
        self.show_text = False
