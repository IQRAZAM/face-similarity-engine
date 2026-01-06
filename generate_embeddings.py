import os
import json
from deepface import DeepFace
from db import get_db_connection

DATASET_FOLDER = "dataset"

# Connect to DB
db = get_db_connection()
cursor = db.cursor()

for filename in os.listdir(DATASET_FOLDER):
    if filename.lower().endswith((".jpg", ".png")):
        image_path = os.path.join(DATASET_FOLDER, filename)
        try:
            # Generate embedding using DeepFace
            embedding = DeepFace.represent(
                img_path=image_path,
                model_name="Facenet",
                enforce_detection=False
            )[0]["embedding"]

            embedding_json = json.dumps(embedding)

            # Insert into DB
            cursor.execute(
                "INSERT INTO face_embeddings (image_name, embedding) VALUES (%s, %s)",
                (filename, embedding_json)
            )
            db.commit()
            print(f"Inserted embedding for {filename}")

        except Exception as e:
            print(f"Error processing {filename}: {e}")

db.close()
print("All embeddings inserted successfully!")
