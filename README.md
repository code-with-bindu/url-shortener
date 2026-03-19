# 🔗 Dockerized URL Shortener with Click Tracking

## Project Overview
A fully containerized URL shortener service built with Python Flask 
and Redis, deployed using Docker Compose with click tracking.

## 🚀 Features
- Shorten any long URL instantly
- Redirects short links to original URL
- Tracks click count for each short URL
- Fully containerized with Docker
- Redis database for fast storage

## 🛠️ Technologies Used
- Python (Flask)
- Redis Database
- Docker & Docker Compose
- REST API

## 🐳 Docker Architecture
- Container 1: Python Flask Web App
- Container 2: Redis Database
- Connected via Docker Compose network

## ▶️ How to Run
1. Clone the repository
2. Run: docker compose up --build
3. Open: http://localhost:5000

## 📸 Screenshots

### Home Page
![Home Page](home.png)

### URL Shortened
![URL Shortened](shortened.png)

### Click Stats
![Stats](stats.png)

## 📊 API Endpoints
- / → Home page (shorten URL)
- /<code> → Redirects to original URL
- /stats/<code> → Shows click statistics
