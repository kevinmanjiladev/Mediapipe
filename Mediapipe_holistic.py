# MediaPipe Hands
# =================

# MediaPipe finds 21 dots on your hand.

# We draw those dots so you can “see” what the computer sees.

import cv2
import mediapipe as mp

mp_holistic=mp.solutions.holistic
mp_draw=mp.solutions.drawing_utils

cap=cv2.VideoCapture(0)
holistic=mp_holistic.Holistic()

while True:
    success,img=cap.read()
    img=cv2.flip(img,1)
    rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    result=holistic.process(rgb)

    if result.face_landmarks:
        mp_draw.draw_landmarks(img,result.face_landmarks,mp_holistic.FACEMESH_TESSELATION)

    if result.pose_landmarks:   
        mp_draw.draw_landmarks(img,result.pose_landmarks,mp_holistic.POSE_CONNECTIONS)

    if result.left_hand_landmarks:
        mp_draw.draw_landmarks(img,result.left_hand_landmarks,mp_holistic.HAND_CONNECTIONS)
    
    if result.right_hand_landmarks:
        mp_draw.draw_landmarks(img,result.right_hand_landmarks,mp_holistic.HAND_CONNECTIONS)
    
    cv2.imshow("Mediapipe Holistic Landmarks",img)
    if cv2.waitKey(1)& 0XFF==ord('q'):
        break
cap.release()
cv2.destroyAllWindows()