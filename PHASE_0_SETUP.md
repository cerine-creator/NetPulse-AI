# 🔧 PHASE 0: ENVIRONMENT SETUP & INITIALIZATION

## 📋 Overview

Phase 0 establishes the foundational development environment. This checklist ensures all prerequisites are installed, configured, and tested before moving to Phase 1 (Backend Base).

**Estimated Time:** 2-3 hours
**Difficulty:** Low
**Prerequisites:** Basic command line knowledge

---

## ✅ Phase 0 Checklist

### 1. SYSTEM REQUIREMENTS & PREREQUISITES

#### [ ] 1.1 Operating System Check
- **Status:** START
- **Action:** Verify your OS
  ```powershell
  # Windows
  wmic os get version
  # OR Check Settings > System > About
  ```
- **Required:** Windows 10+, macOS 10.15+, or Linux (Ubuntu 20.04+)
- **Notes:** You're on Windows - ✅ Supported

#### [ ] 1.2 Install Git
- **Status:** START
- **Action:** 
  ```powershell
  # Check if installed
  git --version
  
  # If not installed, download from:
  # https://git-scm.com/download/win
  ```
- **Expected Output:** `git version 2.x.x`
- **Verify After:** `git config --list`

#### [ ] 1.3 Install Python 3.11+
- **Status:** START
- **Action:**
  ```powershell
  # Check if installed
  python --version
  
  # Download from: https://www.python.org/downloads/
  # IMPORTANT: Check "Add Python to PATH" during installation
  ```
- **Expected Output:** `Python 3.11.x` or higher
- **Verify After:** 
  ```powershell
  python -c "import sys; print(sys.executable)"
  ```

#### [ ] 1.4 Install Node.js & npm (LTS)
- **Status:** START
- **Action:**
  ```powershell
  # Check if installed
  node --version
  npm --version
  
  # Download from: https://nodejs.org/ (LTS version)
  ```
- **Expected Output:** 
  - `v18.x.x` or higher (Node)
  - `9.x.x` or higher (npm)
- **Verify After:**
  ```powershell
  npm list -g --depth=0
  ```

#### [ ] 1.5 Install Docker Desktop (Recommended)
- **Status:** START
- **Action:**
  ```powershell
  # Check if installed
  docker --version
  docker-compose --version
  
  # Download from: https://www.docker.com/products/docker-desktop
  ```
- **Expected Output:**
  - Docker: `Docker version 24.x.x`
  - Docker Compose: `Docker Compose version 2.x.x`
- **Verify After:**
  ```powershell
  docker run hello-world
  ```
- **Notes:** Install WSL 2 (Windows Subsystem for Linux) when prompted

---

### 2. CODE EDITOR & EXTENSIONS

#### [ ] 2.1 Install Visual Studio Code
- **Status:** START
- **Action:**
  ```powershell
  code --version
  
  # If not installed: https://code.visualstudio.com/
  ```
- **Expected Output:** `1.85.x` or higher

#### [ ] 2.2 Install Essential VS Code Extensions
- **Status:** START
- **Extensions to Install:**
  1. **Python** (Microsoft)
     ```
     ms-python.python
     ```
  2. **Pylance** (Microsoft)
     ```
     ms-python.vscode-pylance
     ```
  3. **ES7+ React/Redux/React-Native snippets** (dsznajder.es7-react-js-snippets)
  4. **Prettier - Code Formatter** (esbenp.prettier-vscode)
  5. **ESLint** (dbaeumer.vscode-eslint)
  6. **Thunder Client** or **REST Client** (for API testing)
  7. **Docker** (ms-azuretools.vscode-docker)
  8. **Git Graph** (mhutchie.git-graph)

- **Installation Method:**
  - Open VS Code
  - Go to Extensions (Ctrl+Shift+X)
  - Search by name and click Install

#### [ ] 2.3 Configure VS Code Settings
- **Status:** START
- **Action:**
  1. Open Command Palette (Ctrl+Shift+P)
  2. Type "Preferences: Open Settings (JSON)"
  3. Add these settings:
  ```json
  {
    "editor.formatOnSave": true,
    "[python]": {
      "editor.defaultFormatter": "ms-python.python",
      "editor.formatOnSave": true
    },
    "[typescript]": {
      "editor.defaultFormatter": "esbenp.prettier-vscode",
      "editor.formatOnSave": true
    },
    "[javascript]": {
      "editor.defaultFormatter": "esbenp.prettier-vscode",
      "editor.formatOnSave": true
    },
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true
  }
  ```

---

### 3. PROJECT INITIALIZATION & REPOSITORY

#### [ ] 3.1 Clone/Initialize Git Repository
- **Status:** START
- **Action:**
  ```powershell
  # Navigate to project directory
  cd c:\Users\Lenoovo\Desktop\NewProject
  
  # Initialize git
  git init
  
  # Configure git (first time only)
  git config --global user.name "Your Name"
  git config --global user.email "your.email@example.com"
  
  # Create initial commit
  git add .
  git commit -m "Initial project structure"
  ```
- **Verify After:**
  ```powershell
  git log
  git status
  ```

#### [ ] 3.2 Create .env Files from Examples
- **Status:** START
- **Action:**
  ```powershell
  # Backend
  cd backend
  Copy-Item .env.example -Destination .env
  
  # Frontend
  cd ..\frontend
  Copy-Item .env.example -Destination .env
  ```
- **Files Created:**
  - `backend/.env`
  - `frontend/.env`

#### [ ] 3.3 Review & Update .env Files
- **Status:** START
- **Backend .env:**
  ```
  APP_NAME=Network Security Learning Platform
  ENVIRONMENT=development
  DEBUG=True
  DATABASE_URL=sqlite:///./network_platform.db
  SECRET_KEY=dev-key-change-in-production
  ```
- **Frontend .env:**
  ```
  VITE_API_URL=http://localhost:8000
  ```
- **⚠️ IMPORTANT:** Never commit `.env` files to git

---

### 4. BACKEND ENVIRONMENT SETUP

#### [ ] 4.1 Create Python Virtual Environment
- **Status:** START
- **Action:**
  ```powershell
  cd backend
  
  # Create virtual environment
  python -m venv venv
  
  # Activate virtual environment
  # Windows:
  .\venv\Scripts\Activate.ps1
  # Or use cmd:
  # venv\Scripts\activate.bat
  ```
- **Expected Output:** `(venv)` prefix in terminal
- **Verify After:**
  ```powershell
  which python
  # Should show path to venv\Scripts\python.exe
  ```

#### [ ] 4.2 Upgrade pip & Install Dependencies
- **Status:** START
- **Action:**
  ```powershell
  # Ensure pip is up to date
  python -m pip install --upgrade pip
  
  # Install requirements
  pip install -r requirements.txt
  ```
- **Expected Output:** "Successfully installed..." messages
- **Time Required:** 3-5 minutes
- **Verify After:**
  ```powershell
  pip list
  # Should see: fastapi, uvicorn, sqlalchemy, pydantic, etc.
  ```

#### [ ] 4.3 Test Backend Server
- **Status:** START
- **Action:**
  ```powershell
  # Make sure venv is activated
  uvicorn app.main:app --reload
  ```
- **Expected Output:**
  ```
  INFO:     Uvicorn running on http://127.0.0.1:8000
  INFO:     Application startup complete
  ```
- **Verify After:** 
  - Open browser: http://localhost:8000
  - Should see JSON response
  - Visit API docs: http://localhost:8000/api/docs

#### [ ] 4.4 Run Backend Tests
- **Status:** START
- **Action:**
  ```powershell
  # Install test dependencies (included in requirements.txt)
  pytest tests/ -v
  ```
- **Expected Output:** 
  - "collected 0 items" (no tests yet)
  - OR tests pass with green checkmarks
- **Notes:** Tests will be added in Phase 1

---

### 5. FRONTEND ENVIRONMENT SETUP

#### [ ] 5.1 Install Node Dependencies
- **Status:** START
- **Action:**
  ```powershell
  # Navigate to frontend
  cd ..\frontend
  
  # Install dependencies
  npm install
  ```
- **Expected Output:** "added xxx packages"
- **Time Required:** 2-3 minutes
- **Verify After:**
  ```powershell
  npm list --depth=0
  # Should see: react, react-dom, vite, typescript, etc.
  ```

#### [ ] 5.2 Test Frontend Development Server
- **Status:** START
- **Action:**
  ```powershell
  # Start development server
  npm run dev
  ```
- **Expected Output:**
  ```
  VITE v5.x.x  ready in xxx ms
  ➜  Local:   http://localhost:5173/
  ```
- **Verify After:**
  - Open browser: http://localhost:5173
  - Should see React homepage
  - Check that Terminal shows HMR (Hot Module Replacement) enabled

#### [ ] 5.3 Test TypeScript Compilation
- **Status:** START
- **Action:**
  ```powershell
  # Check for TypeScript errors
  npx tsc --noEmit
  ```
- **Expected Output:** No errors reported
- **Verify After:**
  ```powershell
  npm run type-check
  # Should complete without errors
  ```

---

### 6. DATABASE SETUP (DEVELOPMENT)

#### [ ] 6.1 Create Database Directories
- **Status:** START
- **Action:**
  ```powershell
  # Navigate to backend
  cd backend
  
  # Create logs directory
  mkdir logs -ErrorAction SilentlyContinue
  ```

#### [ ] 6.2 Initialize SQLite Database (Development)
- **Status:** START
- **Action:**
  ```powershell
  # The database will auto-create on first run
  # But let's create it manually to verify:
  cd backend
  
  # Run a quick Python script
  python -c "
from app.models.user import Base
from sqlalchemy import create_engine
engine = create_engine('sqlite:///network_platform.db')
Base.metadata.create_all(engine)
print('Database initialized!')
"
  ```
- **Verify After:**
  ```powershell
  # Check if database file exists
  ls *.db
  ```

#### [ ] 6.3 Database Connection Test
- **Status:** START
- **Action:**
  ```powershell
  # Start Python REPL
  python
  
  # Run in REPL:
  from sqlalchemy import create_engine, inspect
  engine = create_engine('sqlite:///network_platform.db')
  inspector = inspect(engine)
  print("Tables:", inspector.get_table_names())
  
  # Exit REPL: type 'exit()'
  ```
- **Verify After:** Should list tables or empty list

---

### 7. DOCKER SETUP

#### [ ] 7.1 Verify Docker Installation
- **Status:** START
- **Action:**
  ```powershell
  # Check Docker daemon is running
  docker info
  
  # Test Docker Compose
  docker-compose --version
  ```
- **Expected Output:** Docker info and version details
- **If Docker Not Running:** Start Docker Desktop app

#### [ ] 7.2 Build Docker Images Locally
- **Status:** START
- **Action:**
  ```powershell
  # Navigate to project root
  cd c:\Users\Lenoovo\Desktop\NewProject
  
  # Build images (don't start containers yet)
  docker-compose build
  ```
- **Expected Output:** 
  - "Building backend..."
  - "Building frontend..."
  - "Successfully tagged..."
- **Time Required:** 5-10 minutes (first time)

#### [ ] 7.3 Start Docker Containers
- **Status:** START
- **Action:**
  ```powershell
  # Start services in background
  docker-compose up -d
  
  # View running containers
  docker-compose ps
  ```
- **Expected Output:**
  ```
  NAME                        STATUS
  network-platform-backend    Up
  network-platform-frontend   Up
  ```
- **Verify After:**
  - Backend: http://localhost:8000
  - Frontend: http://localhost:3000

#### [ ] 7.4 View Docker Logs
- **Status:** START
- **Action:**
  ```powershell
  # View all logs
  docker-compose logs
  
  # View specific service logs
  docker-compose logs backend
  docker-compose logs frontend
  
  # Follow logs in real-time
  docker-compose logs -f
  ```
- **Tips:**
  - Press Ctrl+C to exit log view
  - Useful for debugging container issues

#### [ ] 7.5 Stop Docker Containers
- **Status:** START
- **Action:**
  ```powershell
  # Stop containers (keep data)
  docker-compose stop
  
  # Or remove containers completely
  docker-compose down
  
  # Stop and remove volumes (WARNING: deletes data!)
  docker-compose down -v
  ```

---

### 8. API TESTING & VERIFICATION

#### [ ] 8.1 Test Health Endpoints
- **Status:** START
- **Action:**
  ```powershell
  # Using PowerShell
  Invoke-WebRequest -Uri "http://localhost:8000/health" | Select-Object -ExpandProperty Content
  
  # Or use curl (if installed)
  curl http://localhost:8000/health
  ```
- **Expected Output:**
  ```json
  {"status":"healthy","database":"pending","ai_service":"pending"}
  ```

#### [ ] 8.2 Explore Swagger API Documentation
- **Status:** START
- **Action:**
  1. Open browser: http://localhost:8000/api/docs
  2. Browse available endpoints
  3. Click on endpoints to expand and see documentation
- **Tips:**
  - Try "Try it out" button to test endpoints
  - All endpoints will return 501 (Not Implemented) - this is expected

#### [ ] 8.3 Test Frontend Homepage
- **Status:** START
- **Action:**
  1. Open browser: http://localhost:3000
  2. Verify page loads with heading "Welcome to Network Security Lab"
  3. Verify Tailwind styles are applied (dark theme with gradients)
  4. Check browser console (F12 > Console) for any errors
- **Expected:** No console errors, responsive design works

---

### 9. DEVELOPMENT TOOLS SETUP

#### [ ] 9.1 Install Postman or Thunder Client
- **Status:** START
- **Options:**
  - **Thunder Client** (lighter, built into VS Code)
    - Open VS Code
    - Go to Extensions
    - Search "Thunder Client"
    - Click Install
  - **Postman** (heavier but more features)
    - Download: https://www.postman.com/downloads/
- **Purpose:** Test API endpoints without writing code

#### [ ] 9.2 Set Up Thunder Client Workspace (Optional)
- **Status:** START
- **Action:**
  1. Open Thunder Client in VS Code
  2. Create a new collection: "Network Platform"
  3. Add requests for each API endpoint:
     - GET http://localhost:8000/
     - GET http://localhost:8000/health
  4. Save requests for later use

#### [ ] 9.3 Install Database GUI Tool (Optional)
- **Status:** START
- **Options:**
  - **DBeaver Community** (free, comprehensive)
    - Download: https://dbeaver.io/download/
  - **SQLiteStudio** (lightweight, SQLite only)
    - Download: https://sqlitestudio.pl/
- **Purpose:** View and manage database tables visually

---

### 10. VERIFICATION & CHECKLIST

#### [ ] 10.1 System Readiness Check
- **Status:** START
- **Checklist:**
  - [ ] Python 3.11+ installed and in PATH
  - [ ] Node.js & npm installed
  - [ ] Git installed and configured
  - [ ] VS Code installed with extensions
  - [ ] Docker Desktop installed and running
  - [ ] Virtual environment created and activated

#### [ ] 10.2 Backend Readiness Check
- **Status:** START
- **Checklist:**
  - [ ] Backend dependencies installed (`pip list`)
  - [ ] FastAPI server starts without errors
  - [ ] http://localhost:8000 returns JSON
  - [ ] http://localhost:8000/api/docs loads
  - [ ] Database file created (`network_platform.db`)
  - [ ] No TypeScript errors in backend

#### [ ] 10.3 Frontend Readiness Check
- **Status:** START
- **Checklist:**
  - [ ] Frontend dependencies installed (`npm list`)
  - [ ] Frontend dev server starts (`npm run dev`)
  - [ ] http://localhost:5173 loads homepage
  - [ ] Tailwind CSS styles applied (dark theme visible)
  - [ ] No console errors
  - [ ] TypeScript compiles without errors

#### [ ] 10.4 Docker Readiness Check
- **Status:** START
- **Checklist:**
  - [ ] Docker images build successfully
  - [ ] Docker containers start with `docker-compose up`
  - [ ] Both services accessible (8000 & 3000)
  - [ ] Logs show no critical errors
  - [ ] Services can be stopped and removed cleanly

#### [ ] 10.5 Final System Health Check
- **Status:** START
- **Action:**
  ```powershell
  # Run comprehensive check script
  Write-Host "=== SYSTEM READINESS CHECK ===" -ForegroundColor Green
  Write-Host "Python: $(python --version)" -ForegroundColor Cyan
  Write-Host "Node: $(node --version)" -ForegroundColor Cyan
  Write-Host "npm: $(npm --version)" -ForegroundColor Cyan
  Write-Host "Docker: $(docker --version)" -ForegroundColor Cyan
  Write-Host "Git: $(git --version)" -ForegroundColor Cyan
  Write-Host "Backend venv: $((Test-Path 'backend\venv\Scripts\python.exe') ? '✓' : '✗')" -ForegroundColor Yellow
  Write-Host "Frontend node_modules: $((Test-Path 'frontend\node_modules') ? '✓' : '✗')" -ForegroundColor Yellow
  ```

---

### 11. DOCUMENTATION & NEXT STEPS

#### [ ] 11.1 Create Phase 0 Completion Report
- **Status:** START
- **Action:** Create file `PHASE_0_COMPLETION.md`:
  ```markdown
  # Phase 0 Completion Report
  
  **Date:** [Today's Date]
  **Time Spent:** [Hours]
  **Status:** ✅ COMPLETE
  
  ## Verified Components
  - [ ] Python & Virtual Environment
  - [ ] Node.js & npm
  - [ ] FastAPI Backend
  - [ ] React Frontend
  - [ ] Docker Setup
  - [ ] Database Initialization
  
  ## Environment Details
  - Python: 3.11.x
  - Node: 18.x.x
  - Docker: 24.x.x
  
  ## Next Steps
  → Proceed to Phase 1: Backend Base
  → Focus: Authentication system & JWT
  ```

#### [ ] 11.2 Bookmark Important URLs
- **Status:** START
- **URLs:**
  - http://localhost:8000 (Backend health)
  - http://localhost:8000/api/docs (Swagger UI)
  - http://localhost:3000 (Frontend)
  - http://localhost:3000/users (User management - TBD)

#### [ ] 11.3 Review Phase 1 Planning
- **Status:** START
- **Read:** See main `README.md` for Phase 1 details
- **Focus Areas:**
  1. User authentication (JWT)
  2. Database models
  3. RBAC (Role-based access control)
  4. Validation schemas

---

## 🆘 TROUBLESHOOTING

### Python Issues

**Problem:** `python` command not found
- **Solution:** 
  1. Reinstall Python from python.org
  2. **CHECK:** "Add Python to PATH" during installation
  3. Restart terminal after installation

**Problem:** Virtual environment activation fails
- **Solution:**
  ```powershell
  # Try alternative activation method
  . .\venv\Scripts\Activate.ps1
  
  # Or use cmd instead of PowerShell
  venv\Scripts\activate.bat
  ```

### Node.js Issues

**Problem:** `npm install` fails with permission errors
- **Solution:**
  ```powershell
  # Clear npm cache
  npm cache clean --force
  
  # Try install again
  npm install
  ```

**Problem:** Port 3000 already in use
- **Solution:**
  ```powershell
  # Find process using port 3000
  netstat -ano | findstr :3000
  
  # Kill process (replace PID)
  taskkill /PID 12345 /F
  ```

### Docker Issues

**Problem:** Docker daemon not running
- **Solution:** Start Docker Desktop application
- **Verify:** `docker ps` should work

**Problem:** Containers won't start
- **Solution:**
  ```powershell
  # Remove old containers
  docker-compose down
  
  # Rebuild images
  docker-compose build --no-cache
  
  # Start fresh
  docker-compose up
  ```

### Database Issues

**Problem:** SQLite database permission error
- **Solution:**
  ```powershell
  # Delete old database
  rm backend\network_platform.db
  
  # Run backend (creates new DB)
  cd backend
  uvicorn app.main:app --reload
  ```

---

## 📞 GETTING HELP

If you encounter issues not covered here:

1. **Check logs:**
   ```powershell
   # Backend logs
   docker-compose logs backend
   
   # Frontend logs (browser console)
   # F12 > Console tab
   ```

2. **Search documentation:**
   - FastAPI: https://fastapi.tiangolo.com/
   - React: https://react.dev/
   - TypeScript: https://www.typescriptlang.org/

3. **Common resources:**
   - GitHub Issues
   - Stack Overflow
   - Community Discord

---

## ✨ SUCCESS CHECKLIST

If all items below are checked, **Phase 0 is COMPLETE**:

- [ ] All system prerequisites installed
- [ ] VS Code configured with extensions
- [ ] Git repository initialized
- [ ] Backend environment ready & tested
- [ ] Frontend environment ready & tested
- [ ] Docker containers build and run
- [ ] Database initialized
- [ ] No errors in logs
- [ ] All URLs accessible and responding

---

**🎉 Ready for Phase 1!**

Once Phase 0 is complete, you're ready to start building the authentication system and backend API endpoints in Phase 1.

---

*Last Updated: June 9, 2026*
*Duration: 2-3 hours*
*Difficulty: Low to Medium*
