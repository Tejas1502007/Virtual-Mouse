import pyautogui
import numpy as np

class MouseController:
    def __init__(self, frame_reduction=50, frame_width=640, frame_height=480):
        self.frame_reduction = frame_reduction
        self.frame_width = frame_width
        self.frame_height = frame_height
        self.screen_w, self.screen_h = pyautogui.size()
        self.ploc_x, self.ploc_y = 0, 0
        self.smooth = 5  # Smoothing factor for cursor movement
        
        # Disable pyautogui fail-safe
        pyautogui.FAILSAFE = False
        
        print(f"Screen resolution: {self.screen_w}x{self.screen_h}")

    def move_cursor(self, x, y):
        """
        Move the cursor based on hand position
        :param x: X coordinate from hand detection
        :param y: Y coordinate from hand detection
        """
        # Convert coordinates
        # Reduce frame size to avoid cursor going to the edges
        frame_x = self.frame_width - self.frame_reduction
        frame_y = self.frame_height - self.frame_reduction
        
        # Convert to screen coordinates
        x = np.interp(x, (self.frame_reduction//2, frame_x), (0, self.screen_w))
        y = np.interp(y, (self.frame_reduction//2, frame_y), (0, self.screen_h))
        
        # Smoothen values
        curr_x = self.ploc_x + (x - self.ploc_x) / self.smooth
        curr_y = self.ploc_y + (y - self.ploc_y) / self.smooth
        
        # Move mouse
        try:
            pyautogui.moveTo(curr_x, curr_y)
            self.ploc_x, self.ploc_y = curr_x, curr_y
        except Exception as e:
            print(f"Error moving cursor: {str(e)}")
    
    def right_click(self):
        """
        Perform a right-click at the current cursor position
        :return: True if successful, False otherwise
        """
        try:
            pyautogui.rightClick()
            return True
        except Exception as e:
            print(f"Error performing right click: {str(e)}")
            return False
            
    def left_click(self):
        """
        Perform a left-click at the current cursor position
        :return: True if successful, False otherwise
        """
        try:
            pyautogui.click()
            return True
        except Exception as e:
            print(f"Error performing left click: {str(e)}")
            return False