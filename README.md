# TeamForge AI 🤖

AI-powered Team Formation and Decision Support Platform

## 📌 Project Overview

TeamForge AI is a web-based platform that helps create the most suitable project teams using artificial intelligence.

Instead of manually evaluating team members, the system analyzes users' skills, proficiency levels, and project role requirements to recommend the best candidates for each role. It also provides an overall team quality score and explains why each candidate was selected.

This project was developed as the final Capstone Project for the ECS Data Science & Artificial Intelligence Program.

---

## ✨ Features

- User authentication (JWT)
- User registration & login
- Project creation
- Required skill definition
- Required role definition
- AI-assisted team recommendation
- Candidate-role matching
- Team quality analysis
- Skill coverage analysis
- Recommended and unselected candidate reports

---

## 🛠 Technologies

### Frontend
- React
- Vite
- JavaScript
- Axios

### Backend
- FastAPI
- SQLAlchemy
- SQLite
- JWT Authentication
- REST API

---

## 🧠 AI Matching Logic

The recommendation system evaluates candidates according to:

- Skill compatibility
- Skill level
- Required project roles
- Role suitability
- Team balance
- Overall project coverage

Each candidate receives a compatibility score, and the system recommends the most suitable team.

---

## 📸 Screenshots

### Dashboard

(Add dashboard screenshot)

### Project Creation

(Add project creation screenshot)

### AI Team Recommendation

(Add recommendation screenshot)

### Team Analysis

(Add analysis screenshot)

---

## 🚀 Installation

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

---

## 📂 Project Structure

```
TeamForgeAI/
│
├── backend/
│
├── frontend/
│
└── README.md
```

---

## 🎯 Future Improvements

- Machine Learning based recommendation engine
- Team personality compatibility analysis
- Collaboration history evaluation
- Project success prediction
- Explainable AI recommendations
- Multi-project optimization

---

## 👩‍💻 Developer

Rabia Ceyda Eken

ECS Capstone Project
