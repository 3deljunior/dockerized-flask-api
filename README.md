# 🚀 Flask API (Dockerized)

A simple production-ready Flask API containerized with Docker and served using Gunicorn.

## ✨ Features

* Flask REST API with multiple endpoints
* JSON responses
* Logging included
* Ready for production with Gunicorn
* Lightweight Docker image (Alpine-based)

## 🧱 Project Structure

```
flask-docker-app/
├── Dockerfile
├── requirements.txt
└── src/
    └── main.py
```

## ⚙️ Build & Run

```bash
# Build image
docker build -t flask-prod-app .

# Run container
docker run -d -p 8080:8080 flask-prod-app
```

## 🌐 Endpoints

| Endpoint        | Method | Example               | Description            |
| --------------- | ------ | --------------------- | ---------------------- |
| `/`             | GET    | `/`                   | Welcome message        |
| `/hello/<name>` | GET    | `/hello/Youssef`      | Personalized greeting  |
| `/sum`          | POST   | JSON `{"a":5,"b":10}` | Returns sum of numbers |
| `/health`       | GET    | `/health`             | Health check           |

## 🧾 Example Response

```json
{
  "message": "Welcome to the Flask API! 🚀"
}
```

## 🧰 Requirements

* Python 3.11+
* Docker

## 👨‍💻 Author

**Youssef Adel**
*DevOps & Cloud Enthusiast*
