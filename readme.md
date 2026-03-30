# GitHub Cloud Connector (FastAPI)

## 📌 Overview

This project is a simple backend application built using **FastAPI** that integrates with the GitHub API.
It demonstrates authentication using a Personal Access Token (PAT) and performs basic GitHub operations.

---

## 🎥 Demo Video

Watch here:  
[https://www.loom.com/share/your-link](https://www.loom.com/share/f4ac1b9e22994636a74252991801137e)

---

## 🚀 Features

* Authenticate using GitHub Personal Access Token (PAT)
* Fetch repositories of the authenticated user
* Fetch issues from a repository
* Create a new issue in a repository

---

## 🛠️ Tech Stack

* Python
* FastAPI
* Requests
* Dotenv

---

## 📁 Project Structure

```
app/
│── config/
│   └── settings.py
│
│── routes/
│   └── github.py
│
│── services/
│   └── github_service.py
│
│── main.py
│
.env
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```
git clone <your-repo-link>
cd github-connector
```

### 2. Create virtual environment (optional but recommended)

```
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```
pip install fastapi uvicorn requests python-dotenv
```

---

## 🔐 Environment Variables

Create a `.env` file in the root folder:

```
GITHUB_TOKEN=your_personal_access_token
BASE_URL=https://api.github.com
```

👉 You can generate a GitHub token from:
https://github.com/settings/tokens

---

## ▶️ Running the Server

```
uvicorn app.main:app --reload
```

Server will run at:

```
http://127.0.0.1:8000
```

---

## 📬 API Endpoints

### 🔹 Get Repositories

```
GET /repos?page=1&per_page=10
```

---

### 🔹 Get Issues

```
GET /issues?owner=<owner>&repo=<repo>
```

---

### 🔹 Create Issue

```
POST /create-issue
```

#### Body:

```
{
  "owner": "username",
  "repo": "repository-name",
  "title": "Issue title",
  "body": "Optional description"
}
```

---

## 📖 API Docs (Swagger UI)

FastAPI provides built-in documentation:

```
http://127.0.0.1:8000/docs
```

---

## ❗ Notes

* Ensure your GitHub token has required permissions (repo access)
* Do not share your `.env` file publicly

---

## ✅ Conclusion

This project demonstrates basic GitHub API integration with clean structure and REST endpoints using FastAPI.
