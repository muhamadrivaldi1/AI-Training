# Fruit Classification Using YOLOv8

Project ini merupakan implementasi Artificial Intelligence menggunakan YOLOv8 Classification dari Ultralytics untuk melakukan klasifikasi buah berdasarkan gambar.

Model dilatih menggunakan dataset buah dan menghasilkan file model `.pt` yang digunakan untuk proses inference/testing.

---

# Fitur

- Training model menggunakan YOLOv8 Classification
- Inference gambar buah
- Menampilkan popup window hasil prediksi
- Menampilkan label nama buah dan confidence score
- Menggunakan OpenCV untuk rendering image

---

# Struktur Folder

```text
fruit-detection/
│
├── dataset/
│   └── fruits/
│       ├── train/
│       ├── valid/
│       └── test/
│
├── inference_images/
│
├── runs/
│
├── weights/
│   └── best.pt
│
├── train.py
├── inference.py
├── prepare_dataset.py
├── requirements.txt
└── README.md

Persyaratan
Python 3.11
YOLOv8 (Ultralytics)
OpenCV
PyTorch

# =========================================
# 1. MASUK KE FOLDER PROJECT
# =========================================
# =========================================
# 2. BUAT VIRTUAL ENVIRONMENT PYTHON 3.11
# =========================================
py -3.11 -m venv venv

# Virtual Environment
venv/

# Python cache
__pycache__/
*.pyc

# YOLO training cache
runs/

# Dataset
dataset/

# VSCode
.vscode/

# Windows
Thumbs.db
# =========================================
# 3. AKTIFKAN VENV
# =========================================
.\venv\Scripts\activate


# =========================================
# 4. INSTALL SEMUA PACKAGE
# =========================================
pip install -r requirements.txt


# =========================================
# 5. CEK PYTHON
# =========================================
python --version


# =========================================
# 6. JALANKAN PREPARE DATASET
# (JIKA DATASET MASIH CSV)
# =========================================
python prepare_dataset.py


# =========================================
# 7. JALANKAN TRAINING YOLO
# =========================================
python train.py


# =========================================
# 8. SETELAH TRAINING SELESAI
# COPY FILE:
#
# runs/classify/fruit_classifier/weights/best.pt
#
# KE:
#
# weights/best.pt
# =========================================


# =========================================
# 9. MASUKKAN GAMBAR TEST KE:
#
# inference_images/
#
# contoh:
# apple.jpg = 1
# banana.jpg
# orange.jpg
# =========================================


# =========================================
# 10. JALANKAN INFERENCE / TESTING
# =========================================
python inference.py