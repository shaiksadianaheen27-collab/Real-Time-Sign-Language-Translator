
import mediapipe as mp
import cv2

# Use mp.solutions.hands directly after standard import
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils
labels = {
0:"Hello",
1:"Yes",
2:"No",
3:"Thank You",
4:"I Love You"
}

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    imageRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(imageRGB)

    if results.multi_hand_landmarks:

        for handLms in results.multi_hand_landmarks:

            draw.draw_landmarks(
                frame,
                handLms,
                mpHands.HAND_CONNECTIONS)

            x = handLms.landmark[8].x

            if x < 0.2:
                text = labels[0]

            elif x < 0.4:
                text = labels[1]

            elif x < 0.6:
                text = labels[2]

            elif x < 0.8:
                text = labels[3]

            else:
                text = labels[4]

            cv2.putText(frame,
                        text,
                        (20,60),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        2,
                        (0,255,0),
                        3)

    cv2.imshow("Sign Language Translator", frame)

    if cv2.waitKey(1)==27:
        break

cap.release()
cv2.destroyAllWindows()