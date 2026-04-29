import cv2
import mediapipe as mp

mp_pose=mp.solutions.pose
mp_draw=mp.solutions.drawing_utils

pose=mp_pose.Pose()

cap=cv2.VideoCapture(0)

while True:
    success,image=cap.read()
    image=cv2.flip(image,1)
    rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
    result=pose.process(rgb)
    if result.pose_landmarks:
        mp_draw.draw_landmarks(image,result.pose_landmarks,mp_pose.POSE_CONNECTIONS)
    
    cv2.imshow("Mediapipe Pose Detections",image)
    if cv2.waitKey(1)&0XFF==ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
