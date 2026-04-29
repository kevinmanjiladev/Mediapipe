# MediaPipe Hands
# =================

# MediaPipe finds 21 dots on your hand.

# We draw those dots so you can “see” what the computer sees.

import cv2
import mediapipe as mp

mp_hands=mp.solutions.hands
mp_draw=mp.solutions.drawing_utils

cap=cv2.VideoCapture(0)
hands=mp_hands.Hands(max_num_hands=2)

while True:
    success,img=cap.read()
    img=cv2.flip(img,1)
    rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    result=hands.process(rgb)

    if result.multi_hand_landmarks:
        for handlms in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(img,handlms,mp_hands.HAND_CONNECTIONS)
    
    cv2.imshow("Mediapipe Hand Landmarks",img)
    if cv2.waitKey(1)& 0XFF==ord('q'):
        break
cap.release()
cv2.destroyAllWindows()