import numpy as np
import pickle
import cv2
from keras_facenet import FaceNet

# Load FaceNet model
embedder = FaceNet()

# Load saved embeddings
db = pickle.load(open("embeddings.pkl", "rb"))

def recognize_face(face):

    try:
        # Resize face properly
        face = cv2.resize(face, (160, 160))

        # Normalize
        face = face.astype('float32') / 255.0

        # Get embedding
        embedding = embedder.embeddings([face])[0]

        min_dist = float("inf")
        identity = "Unknown"

        for name, db_embedding in db.items():
            dist = np.linalg.norm(db_embedding - embedding)

            if dist < min_dist:
                min_dist = dist
                identity = name

        # ✅ IMPORTANT: relaxed threshold
        if min_dist < 1.0:
            return identity
        else:
            return "Unknown"

    except:
        return "Unknown"