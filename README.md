I'm using this project to familiarize myself with Docker and GitHub CI/CD.

The current implementation pulls information from yfinance and displays a 30 day graph of any given stock ticker.


Here's the folder structure:
```text
StockAnalysis/
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── .dockerignore
│   ├── test_app.py
│   └── Dockerfile
│
├── frontend/
│   ├── index.html
│   ├── .dockerignore
│   ├── script.js
│   └── Dockerfile
│
├── .venv/                  # your local virtual environment
├── .gitignore              # ignores .venv and other junk
├── docker-compose.yml
└── .github/
    └── workflows/
        └── ci.yml
```
