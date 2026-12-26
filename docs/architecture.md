# Architecture
Frontend (React+Vite, port 5173) calls FastAPI backend (port 8000) through Vite proxy `/api`.
Backend stores data in SQLite (`backend/courier.db`, created + seeded on first run).
DSA logic lives in `backend/dsa_engine.py`, API routes in `backend/routes/api.py`.
