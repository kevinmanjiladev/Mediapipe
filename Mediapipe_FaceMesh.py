# MediaPipe Hands
# =================

# MediaPipe finds 21 dots on your hand.

# We draw those dots so you can “see” what the computer sees.

import cv2
import mediapipe as mp

mp_face=mp.solutions.face_mesh
mp_draw=mp.solutions.drawing_utils

cap=cv2.VideoCapture(0)
face=mp_face.FaceMesh(max_num_faces=1)

while True:
    success,img=cap.read()
    img=cv2.flip(img,1)
    rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    result=face.process(rgb)

    if result.multi_face_landmarks:
        for facelms in result.multi_face_landmarks:
            mp_draw.draw_landmarks(img,facelms,mp_face.FACEMESH_TESSELATION)
    
    cv2.imshow("Mediapipe FaceMesh Landmarks",img)
    if cv2.waitKey(1)& 0XFF==ord('q'):
        break
cap.release()
cv2.destroyAllWindows()