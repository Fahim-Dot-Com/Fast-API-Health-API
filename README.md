# ☁️ Cloud API Practice

A beginner-friendly **FastAPI + Docker** project built to practise cloud deployment, APIs, environment variables, and local → cloud workflows.

This project is part of my **Cloud / Infrastructure learning path**, where I’m learning how to deploy, run, scale, and secure real-world data and AI systems.

---

## 🚀 Project Overview

This API is a simple cloud-ready backend service designed to practise the core skills needed for modern deployment.

It includes:

* ⚡ FastAPI web API
* 🐳 Docker support
* ❤️ Health check endpoint
* 🏷️ Version endpoint using environment variables
* 📦 Simple project structure
* ☁️ Ready for future cloud deployment

---

## 🧠 What I’m Practising

This project helps me build practical skills in:

* Building APIs with **FastAPI**
* Running apps locally with **Uvicorn**
* Creating containers with **Docker**
* Using **environment variables**
* Preparing projects for cloud deployment
* Writing better technical documentation
* Building portfolio-ready infrastructure projects

---

## 🛠️ Tech Stack

| Tool    | Purpose                               |
| ------- | ------------------------------------- |
| Python  | Main programming language             |
| FastAPI | API framework                         |
| Uvicorn | Runs the FastAPI server               |
| Docker  | Packages the app into a container     |
| GitHub  | Version control and portfolio hosting |

---

## 📁 Project Structure

```text
.
├── app/
│   └── main.py
├── requirements.txt
├── Dockerfile
└── README.md
```

---

## 🔗 API Endpoints

| Method | Endpoint   | Description                     |
| ------ | ---------- | ------------------------------- |
| GET    | `/`        | Home route                      |
| GET    | `/health`  | Checks if the API is running    |
| GET    | `/version` | Returns the current app version |
| GET    | `/docs`    | Interactive API documentation   |

---

## 💻 Run Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPO_URL
cd YOUR_REPO_NAME
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the API

```bash
uvicorn app.main:app --reload
```

### 4. Open in browser

```text
http://127.0.0.1:8000
```

Interactive API docs:

```text
http://127.0.0.1:8000/docs
```

---

## 🐳 Run with Docker

### 1. Build the Docker image

```bash
docker build -t cloud-api-practice .
```

### 2. Run the container

```bash
docker run -p 8080:8080 -e APP_VERSION=1.0 cloud-api-practice
```

### 3. Open in browser

```text
http://localhost:8080
```

Check the health endpoint:

```text
http://localhost:8080/health
```

Check the version endpoint:

```text
http://localhost:8080/version
```

---

## ⚙️ Environment Variables

| Variable    | Example | Description                  |
| ----------- | ------- | ---------------------------- |
| APP_VERSION | `1.0`   | Sets the current app version |
| PORT        | `8080`  | Sets the container port      |

Example Docker command:

```bash
docker run -p 8080:8080 -e APP_VERSION=1.0 cloud-api-practice
```

---

## 📸 Screenshots

Add screenshots here once the project is running.

Suggested screenshots:

* API running locally
* `/docs` page
* Docker container running
* `/health` response
* GitHub repository view

---

## ☁️ Future Expansion

Planned upgrades:

* ✅ Add Dockerfile
* ✅ Add health check endpoint
* ✅ Add version endpoint
* ⬜ Add SQLite database
* ⬜ Add CRUD endpoints
* ⬜ Upgrade to PostgreSQL
* ⬜ Add Docker Compose
* ⬜ Deploy to the cloud
* ⬜ Add GitHub Actions CI/CD
* ⬜ Add monitoring and logging
* ⬜ Turn into an AI/data API

---

## 🧩 Example Future Architecture

```text
Local FastAPI App
        ↓
Docker Container
        ↓
Cloud Deployment
        ↓
Logging + Monitoring
        ↓
CI/CD with GitHub Actions
```

---

## 🎯 Purpose

The purpose of this project is to practise the foundation of real cloud workflows.

Instead of only learning theory, this project helps me understand how an application moves from:

```text
local machine → Docker container → cloud deployment
```

This is an important step toward building real-world AI, data, and backend systems.

---

## 📌 Status

🚧 Project in progress
Currently building the foundation before expanding into databases, cloud deployment, and basic MLOps.

---

## 👤 Author

**Fahim Akhtar**
GitHub: [Fahim-Dot-Com](https://github.com/Fahim-Dot-Com)
