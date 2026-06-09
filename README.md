# Network Security Learning Platform

## 🎯 Project Overview

An interactive web platform for learning network design and cybersecurity with AI-guided analysis.

**Tech Stack:**
- **Backend:** FastAPI + SQLAlchemy + PostgreSQL
- **Frontend:** React 18 + TypeScript + Tailwind CSS
- **AI:** OpenAI API / LangChain / Local LLM
- **Deployment:** Docker + Railway/Render
- **Testing:** Pytest + Jest + Playwright

## 📦 Project Structure

```
NewProject/
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── models/         # SQLAlchemy database models
│   │   ├── schemas/        # Pydantic validation schemas
│   │   ├── routes/         # API endpoints
│   │   ├── services/       # Business logic
│   │   ├── utils/          # Utilities (security, helpers)
│   │   ├── main.py         # FastAPI app entry point
│   │   └── config.py       # Configuration management
│   ├── tests/              # Unit and integration tests
│   ├── requirements.txt    # Python dependencies
│   ├── Dockerfile          # Backend container
│   └── .env.example        # Environment template
├── frontend/               # React application
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API services
│   │   ├── context/        # React context
│   │   ├── hooks/          # Custom hooks
│   │   ├── App.tsx         # Main app component
│   │   └── index.tsx       # React entry point
│   ├── public/             # Static assets
│   ├── package.json        # Node dependencies
│   ├── tsconfig.json       # TypeScript config
│   ├── vite.config.ts      # Vite config
│   ├── Dockerfile          # Frontend container
│   └── .env.example        # Environment template
├── docker-compose.yml      # Container orchestration
├── .gitignore              # Git ignore rules
├── README.md               # This file
└── PHASE_0_SETUP.md        # Detailed setup instructions
```

## 🚀 Quick Start

### Using Docker (Recommended)
```bash
# Clone and enter project
cd NewProject

# Build and start containers
docker-compose up --build

# Access services
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/api/docs
```

### Without Docker

**Backend Setup:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

**Frontend Setup:**
```bash
cd frontend
npm install
npm run dev
```

## 📚 Documentation

- [Phase 0 Setup Details](./PHASE_0_SETUP.md) - Comprehensive setup checklist
- [API Documentation](http://localhost:8000/api/docs) - Swagger UI (when running)
- [Architecture](./docs/architecture.md) - System design details

## 🔐 Security Notes

- Change `SECRET_KEY` in `.env` before production
- Never commit `.env` files to version control
- Use environment variables for sensitive data
- Enable HTTPS in production
- Implement rate limiting (already configured)

## 📝 License

MIT License
