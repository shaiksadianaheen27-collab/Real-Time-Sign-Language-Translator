import mediapipe as mp

class HandDetector():

    def __init__(self):

        self.hands = mp.solutions.hands.Hands()

    def detect(self,image):

        return self.hands.process(image)