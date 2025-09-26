import cv2
import mediapipe as mp

class HandDetector:
    def __init__(self, mode=False, max_hands=1, detection_con=0.5, track_con=0.5):
        self.mode = mode
        self.max_hands = max_hands
        self.detection_con = detection_con
        self.track_con = track_con
        
        try:
            self.mp_hands = mp.solutions.hands
            self.hands = self.mp_hands.Hands(
                static_image_mode=self.mode,
                max_num_hands=self.max_hands,
                min_detection_confidence=self.detection_con,
                min_tracking_confidence=self.track_con
            )
            self.mp_draw = mp.solutions.drawing_utils
        except Exception as e:
            print(f"Error initializing MediaPipe Hands: {str(e)}")
            raise
    
    def find_hands(self, img, draw=True):
        """
        Find hands in an image
        :param img: Input image
        :param draw: Whether to draw landmarks
        :return: Image with or without drawings
        """
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(img_rgb)
        
        if self.results.multi_hand_landmarks:
            for hand_landmarks in self.results.multi_hand_landmarks:
                if draw:
                    self.mp_draw.draw_landmarks(
                        img, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
        
        return img
    
    def find_position(self, img, hand_no=0, draw=True):
        """
        Find the position of hand landmarks
        :param img: Input image
        :param hand_no: Which hand to detect (0 is first)
        :param draw: Whether to draw landmarks
        :return: List of landmark positions
        """
        lm_list = []
        
        if self.results.multi_hand_landmarks:
            if len(self.results.multi_hand_landmarks) > hand_no:
                my_hand = self.results.multi_hand_landmarks[hand_no]
                
                for id, lm in enumerate(my_hand.landmark):
                    h, w, c = img.shape
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lm_list.append([id, cx, cy])
                    
                    if draw and id in [4, 8, 12, 16, 20]:  # Thumb and fingertips
                        cv2.circle(img, (cx, cy), 10, (255, 0, 255), cv2.FILLED)
        
        return lm_list
    
    def count_fingers_up(self, lm_list):
        """
        Count how many fingers are up
        :param lm_list: List of landmark positions
        :return: Number of fingers that are up
        """
        if len(lm_list) == 0:
            return 0
            
        fingers = []
        
        # Thumb (special case)
        if len(lm_list) > 4:
            if lm_list[4][1] < lm_list[3][1]:  # For right hand
                fingers.append(1)
            else:
                fingers.append(0)
        
        # 4 Fingers
        for tip_id in [8, 12, 16, 20]:  # Index, middle, ring, pinky tips
            if len(lm_list) > tip_id:
                if lm_list[tip_id][2] < lm_list[tip_id - 2][2]:  # If fingertip is higher than middle joint
                    fingers.append(1)
                else:
                    fingers.append(0)
        
        return sum(fingers)