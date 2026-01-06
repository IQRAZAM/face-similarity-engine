![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?style=for-the-badge&logo=flask)
![DeepFace](https://img.shields.io/badge/DeepFace-Face%20Recognition-purple?style=for-the-badge)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Deep%20Learning-orange?style=for-the-badge&logo=tensorflow)
![FaceNet](https://img.shields.io/badge/FaceNet-Face%20Embeddings-blueviolet?style=for-the-badge)
![OpenCV](https://img.shields.io/badge/OpenCV-Image%20Processing-green?style=for-the-badge&logo=opencv)
![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-blue?style=for-the-badge&logo=numpy)
![MySQL](https://img.shields.io/badge/MySQL-Database-darkblue?style=for-the-badge&logo=mysql)
![XAMPP](https://img.shields.io/badge/XAMPP-Local%20Server-orange?style=for-the-badge)
![Bootstrap](https://img.shields.io/badge/Bootstrap-UI-purple?style=for-the-badge&logo=bootstrap)
![HTML5](https://img.shields.io/badge/HTML5-Markup-red?style=for-the-badge&logo=html5)
![CSS3](https://img.shields.io/badge/CSS3-Styling-blue?style=for-the-badge&logo=css3)
![Windows](https://img.shields.io/badge/Windows-OS-blue?style=for-the-badge&logo=windows)

# Face Similarity Engine 🔍🧠

A Flask-based **Face Similarity & Recognition System** that compares an uploaded face image against a dataset of known faces using **deep learning face embeddings**.

This project demonstrates how modern face recognition systems work internally — from face detection to embedding generation and similarity matching.

---

## 🚀 Features

- Upload an image and detect a human face
- Generate deep face embeddings using **FaceNet**
- Compare embeddings using **cosine similarity**
- Display:
  - Uploaded image
  - Top matching faces
  - Similarity percentage
- Prevents matching when **no face is detected**
- Clean UI with dark/purple theme
- Ethical AI usage with transparency (`ETHICS.md`)

---

## 🧠 How It Works (High-Level Flow)

1. User uploads an image
2. Face is detected using **DeepFace**
3. A numerical face embedding is generated
4. Embedding is compared with stored embeddings in the database
5. Top matches are ranked and displayed


---

## 🧠 Face Recognition Model

### 🔹 FaceNet
- A deep learning model trained for face recognition
- Converts a face into a **128-dimensional numerical vector**
- Designed to focus on **facial features**, not clothing, makeup, or background

Used via:
```python
DeepFace.represent(
    img_path=image_path,
    model_name="Facenet",
    enforce_detection=True
)
## Installation & Setup

1️⃣ Clone the Repository
   `git clone https://github.com/your-username/face_similarity_engine.git`
    `cd face_similarity_engine`

2️⃣ Create & Activate Virtual Environment
    `python -m venv venv`
Activate it (Windows):

     `venv\Scripts\activate`

3️⃣ Install Dependencies

   `pip install -r requirements.txt`
-(TensorFlow is large (~300MB). Please wait for the download to complete.)
4️⃣ Database Setup (MySQL)

Start XAMPP → MySQL

Create database:

`CREATE DATABASE face_db;`


Create table:

```CREATE TABLE face_embeddings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    image_name VARCHAR(255),
    embedding LONGTEXT
);```
5️⃣ Add Dataset Images

Place known face images inside:

static/dataset/


Example:

-static/dataset/iu.jpg
-static/dataset/person2.jpg

6️⃣ Generate Face Embeddings

Run:
`python generate_embeddings.py`
This will:
-Detect faces in dataset images
-Generate embeddings
-Store them in the database

7️⃣ Run the Application
   `python app.py`
Open in browser:
    `http://127.0.0.1:5000`

## Usage

-Upload a clear image containing a human face
-Click Search
### View:
-Uploaded image
-Top face matches
-Similarity percentages
If no face is detected, the system will display an error message.
## ⚠️ Limitations

-Accuracy depends on image quality
-Extreme side angles may reduce detection accuracy
-Small datasets limit recognition capability
-Not suitable for real-world identity verification
