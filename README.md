# Team Task Manager

A polished full-stack task management app built with **FastAPI + React + Vite**.

## Submission summary

- GitHub repo: `https://github.com/bamishr/RestProject_ReadyApi`
- Live URL: Not deployed yet (use Railway or Docker deployment below)
- README: this file
- Demo video: record a 2–5 minute walkthrough showing app features and deployment

## Key features

- User authentication with signup/login and JWT bearer tokens
- Project creation and team membership management
- Role-based access control: Admin and Member
- Task creation, assignment, status updates, and due dates
- Dashboard metrics for projects, assigned tasks, overdue tasks, and status breakdown
- SQLite persistence for backend data storage
- Full-stack deployment support via Docker

## Architecture

- `backend/` — FastAPI backend with authentication, project and task APIs, and SQLite persistence
- `frontend/` — React/Vite SPA for login/signup, dashboard, team management, and task workflows
- `Dockerfile` — builds the frontend and packages the backend for deployment
- `.dockerignore` — excludes local artifacts from Docker builds

## Local setup

### Backend

1. Activate the virtual environment:
   ```powershell
   d:\RestProject\.venv\Scripts\Activate.ps1
   ```
2. Install backend dependencies:
   ```powershell
   .venv\Scripts\python.exe -m pip install -r backend/requirements.txt
   ```
3. Start the backend:
   ```powershell
   .venv\Scripts\python.exe -m uvicorn backend.app:app --reload --host 127.0.0.1 --port 8000
   ```

### Frontend

1. Open a separate terminal and change directory:
   ```powershell
   cd d:\RestProject\frontend
   ```
2. Install frontend dependencies:
   ```powershell
   npm install
   ```
3. Start the frontend:
   ```powershell
   npm run dev
   ```

Open `http://localhost:5173/` in your browser to use the app.

## Deployment

### Railway deployment

1. Push this repository to GitHub.
2. Create a new Railway project and connect the repository.
3. Use the existing `railway.json` file in the repo.
4. Railway will build the project from the root `Dockerfile`.
5. Set the following environment variables in Railway:
   - `SECRET_KEY=supersecretvalue` (or a secure custom value)
   - `DATABASE_URL=sqlite:///./backend/taskmanager.db` (optional)
6. Deploy and Railway will publish a live URL.

### Docker deployment

1. Build the Docker image:
   ```powershell
   docker build -t team-task-manager .
   ```
2. Run the container:
   ```powershell
   docker run -p 8080:8080 team-task-manager
   ```
3. Open the app in your browser at the live URL provided by your hosting service.

## API endpoints

- `POST /auth/signup` — register a new user
- `POST /auth/login` — authenticate and receive a JWT token
- `GET /users/me` — retrieve current user profile
- `GET /projects` — list projects for the current user
- `POST /projects` — create a new project
- `POST /projects/{project_id}/members` — add or update project members
- `GET /projects/{project_id}/tasks` — list tasks for a project
- `POST /projects/{project_id}/tasks` — create a task
- `PATCH /tasks/{task_id}` — update task status, assignee, or due date
- `GET /dashboard` — retrieve dashboard metrics

## Demo video guide

A strong 2–5 minute demo should include:

1. Signing up a new user and logging in
2. Creating a new project
3. Adding tasks and assigning members
4. Viewing dashboard metrics and role-based access
5. Showing the deployment URL once the app is live

## Notes

- Use `Authorization: Bearer <token>` for authenticated API requests.
- The frontend stores the JWT token in `localStorage` for the session.
- Deployment uses `PORT` automatically when hosted in Docker-compatible services.
