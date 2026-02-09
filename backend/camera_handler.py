"""
Camera Handler - Backend
Manages webcam initialization and frame capture
"""

import cv2

class CameraHandler:
    def __init__(self, camera_index=0):
        """Initialize camera"""
        self.camera_index = camera_index
        self.cap = None
        
    def start(self):
        """Start camera capture"""
        self.cap = cv2.VideoCapture(self.camera_index)
        if not self.cap.isOpened():
            raise Exception("Could not open camera")
        return True
    
    def read_frame(self):
        """Read a frame from camera"""
        if self.cap is None:
            return None, None
        
        ret, frame = self.cap.read()
        if ret:
            frame = cv2.flip(frame, 1)  # Mirror effect
        return ret, frame
    
    def get_frame_dimensions(self):
        """Get frame width and height"""
        if self.cap is None:
            return None, None
        
        width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        return width, height
    
    def release(self):
        """Release camera resources"""
        if self.cap is not None:
            self.cap.release()
