import mediapipe as mp

mp_face = mp.solutions.face_detection

detector = mp_face.FaceDetection(
    model_selection=1,
    min_detection_confidence=0.6
)

def detect_faces(image):

    rgb = image[:, :, ::-1]

    result = detector.process(rgb)

    if not result.detections:
        return []

    return result.detections