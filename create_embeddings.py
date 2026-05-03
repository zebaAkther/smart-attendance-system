import os
import cv2
import numpy as np
import pickle
from keras_facenet import FaceNet

embedder = FaceNet()
database = {}

for person in os.listdir("dataset"):
    person_path = f"dataset/{person}"
    embeddings = []

    for img_name in os.listdir(person_path):
        img_path = f"{person_path}/{img_name}"
        img = cv2.imread(img_path)

        if img is None:
            continue

        img = cv2.resize(img, (160,160))
        emb = embedder.embeddings([img])[0]
        embeddings.append(emb)

    if embeddings:
        database[person] = np.mean(embeddings, axis=0)

pickle.dump(database, open("embeddings.pkl", "wb"))
print("Embeddings saved!")