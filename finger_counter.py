import cv2
import mediapipe as mp

mp_hands=mp.solutions.hands
mp_draw=mp.solutions.drawing_utils

cap=cv2.VideoCapture(0)

hands=mp_hands.Hands(max_num_hands=1)

tip_ids=[4,8,12,16,20]

while(True):
    success,img=cap.read()
    img=cv2.flip(img,1)
    h,w,c=img.shape

    rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    result=hands.process(rgb)


    fingers=[]

    if result.multi_hand_landmarks:
        hand=result.multi_hand_landmarks[0]
        lmlist=[]
        for id,lm in enumerate(hand.landmark):
            lmlist.append([id,int(lm.x*w),int(lm.y*h)])

        mp_draw.draw_landmarks(img,hand,mp_hands.HAND_CONNECTIONS)
        if lmlist[4][1]<lmlist[3][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        for id in range(1,5):
            if lmlist[tip_ids[id]][2]<lmlist[tip_ids[id]-2][2]:
                fingers.append(1)
            else:
                fingers.append(0)
        total=fingers.count(1)
        cv2.putText(img,f"Fingers: {total}", (50, 80),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.8, (0, 255, 0), 3)

    cv2.imshow("Hand landmarks",img)
    if cv2.waitKey(1)&0XFF==ord('q'):
        break
cap.release()
cv2.destroyAllWindows()

