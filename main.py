import cv2
import math
import time
import numpy as np
from hand_detector import HandDetector
from mouse_controller import MouseController

print("Starting Simple Virtual Mouse application...")

# Try different camera indices if the default doesn't work
def try_cameras():
    for i in range(3):  # Try camera indices 0, 1, 2
        print(f"Trying camera index {i}...")
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret and frame is not None and frame.size > 0:
                print(f"Successfully connected to camera {i}")
                return cap, frame
            else:
                print(f"Camera {i} opened but couldn't read frame")
                cap.release()
        else:
            print(f"Failed to open camera {i}")
    return None, None

# Initialize components
try:
    # Try to find a working camera
    cap, frame = try_cameras()
    if cap is None:
        raise Exception("Could not find a working camera")
    
    frame_height, frame_width = frame.shape[:2]
    print(f"Camera resolution: {frame_width}x{frame_height}")
    
    # Initialize hand detector
    detector = HandDetector(detection_con=0.7, track_con=0.5)
    print("Hand detector initialized")
    
    # Initialize mouse controller
    mouse = MouseController(frame_reduction=50, frame_width=frame_width, frame_height=frame_height)
    print("Mouse controller initialized")
    
    # Status tracking
    last_action_time = time.time()
    
except Exception as e:
    print(f"Error initializing components: {str(e)}")
    exit(1)

# Main loop
try:
    print("Starting main loop...")
    
    while True:
        success, img = cap.read()
        if not success or img is None or img.size == 0:
            print("Failed to read valid frame")
            time.sleep(0.1)  # Short delay before trying again
            continue
            
        # Flip the image horizontally for a more intuitive experience
        img = cv2.flip(img, 1)
        
        # Process the image to find hands
        try:
            img = detector.find_hands(img, draw=True)
            lm_list = detector.find_position(img, draw=False)
        except Exception as e:
            print(f"Error in hand detection: {str(e)}")
            lm_list = []
        
        # GESTURE CONTROLS
        if len(lm_list) > 0:
            # Add visual indicator that hand is detected
            cv2.putText(img, "Hand Detected", (10, 30), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            # Count fingers that are up
            fingers_up = detector.count_fingers_up(lm_list)
            
            # Display number of fingers up
            cv2.putText(img, f"Fingers: {fingers_up}", (10, 50), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            # 1. CURSOR MOVEMENT - Always track index finger
            if len(lm_list) >= 9:  # Make sure we have at least index finger tip
                x1, y1 = lm_list[8][1], lm_list[8][2]  # Index finger tip
                mouse.move_cursor(x1, y1)
            
            current_time = time.time()
            
            # 2. CLICK DETECTION - Based on index and middle fingers
            if fingers_up == 2 and len(lm_list) >= 13:
                # Check if it's specifically index and middle fingers up
                if lm_list[8][2] < lm_list[5][2] and lm_list[12][2] < lm_list[9][2]:
                    # Calculate the distance between index and middle fingertips
                    index_tip = (lm_list[8][1], lm_list[8][2])
                    middle_tip = (lm_list[12][1], lm_list[12][2])
                    distance = math.sqrt((index_tip[0] - middle_tip[0])**2 + (index_tip[1] - middle_tip[1])**2)
                    
                    # Draw a line between fingertips for visual feedback
                    cv2.line(img, index_tip, middle_tip, (0, 255, 0), 2)
                    
                    # Display the distance for debugging
                    cv2.putText(img, f"Dist: {int(distance)}", (10, 70), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                    
                    # RIGHT CLICK - When fingers are brought together (clicking motion)
                    if distance < 30 and (current_time - last_action_time) > 0.3:
                        success = mouse.right_click()
                        if success:
                            last_action_time = current_time
                            # Add visual feedback
                            cv2.putText(img, "Right Click", (120, 30), 
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
                    
                    # LEFT CLICK - When fingers are apart (peace sign)
                    elif distance > 70 and (current_time - last_action_time) > 0.3:
                        success = mouse.left_click()
                        if success:
                            last_action_time = current_time
                            # Add visual feedback
                            cv2.putText(img, "Left Click", (120, 30), 
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                    
        
        # Display output
        cv2.imshow("Simple Virtual Mouse", img)
        
        # Check for key presses
        key = cv2.waitKey(1)
        if key == ord('q'):
            break

except Exception as e:
    print(f"Error in main loop: {str(e)}")
finally:
    # Clean up
    if 'cap' in locals() and cap is not None:
        cap.release()
    cv2.destroyAllWindows()
    print("Application terminated")