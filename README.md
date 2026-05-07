# Cloud-Based Sentiment Analysis Web Application Using Machine Learning

## Deskripsi Project
Project ini merupakan aplikasi web berbasis machine learning untuk melakukan analisis sentimen terhadap suatu teks atau komentar. Aplikasi dapat memprediksi apakah suatu komentar termasuk sentimen positif atau negatif.

Project ini dibuat menggunakan:
- Python
- FastAPI
- Scikit-Learn
- Docker
- HTML/CSS

Selain itu, aplikasi juga telah dikonfigurasi menggunakan Docker sehingga dapat dijalankan secara containerized dan siap untuk deployment ke cloud.

---

# Features
- Prediksi sentimen teks
- Web interface sederhana dan interaktif
- Machine learning model menggunakan Scikit-Learn
- Docker containerization
- Siap deployment ke cloud

---

# Tech Stack

| Technology | Description |
|---|---|
| Python | Bahasa pemrograman utama |
| FastAPI | Framework backend web |
| Scikit-Learn | Machine learning model |
| HTML/CSS | Frontend interface |
| Docker | Containerization |

---

# Project Structure

```bash
sentiment-analysis-app/
│
├── app.py
├── Dockerfile
├── requirements.txt
├── model.pkl
├── vectorizer.pkl
│
└── templates/
    └── index.html
```

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/USERNAME/REPOSITORY.git
```

## 2. Masuk ke Folder Project

```bash
cd sentiment-analysis-app
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Application

Jalankan aplikasi menggunakan command berikut:

```bash
uvicorn app:app --reload
```

Buka browser:

```bash
http://127.0.0.1:8000
```

---

# Docker Usage

## Build Docker Image

```bash
docker build -t sentiment-app .
```

## Run Docker Container

```bash
docker run -p 8000:8000 sentiment-app
```

Buka browser:

```bash
http://localhost:8000
```

---

# Machine Learning Model

Model machine learning dibuat menggunakan algoritma klasifikasi teks dengan Scikit-Learn.

Tahapan model:
- Data preprocessing
- Text vectorization
- Model training
- Sentiment prediction

---

# Cloud Computing Implementation

Project ini mendukung implementasi cloud computing melalui:
- Docker containerization
- Cloud deployment
- CI/CD automation
- Online application hosting

---

# Example Prediction

Input:

```bash
Aplikasi ini sangat bagus dan mudah digunakan
```

Output:

```bash
Positive
```

---

# Author

Made by Shofwan Raditya

