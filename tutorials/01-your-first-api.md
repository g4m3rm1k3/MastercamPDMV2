# Tutorial 1: Your First API Endpoint

## What You'll Learn

By the end of this tutorial, you will understand:
- What an API is and why we need one
- How HTTP works (the protocol that powers the web)
- What FastAPI is and why it's excellent for enterprise applications
- How to structure Python projects professionally
- How to test your API with curl
- Git version control best practices

**Time estimate**: 45-60 minutes (take your time, understand everything)

---

## Part 1: Understanding APIs

### What is an API?

**API** stands for **Application Programming Interface**. Let's break that down:

- **Application**: A program (our PDM system)
- **Programming**: Code that talks to it
- **Interface**: The "contract" defining how to talk to it

Think of a restaurant:
- The **menu** is the API - it tells you what you can order
- The **kitchen** is the backend - it does the actual work
- The **waiter** carries requests and responses back and forth

Your React frontend will be the customer. FastAPI will be the kitchen.

### Why Do We Need an API?

In your PDM system:

```
┌─────────────────┐         ┌─────────────────┐         ┌─────────────┐
│  React UI       │  HTTP   │  FastAPI        │  HTTP   │  GitLab     │
│  (Customer)     │ ──────► │  (Kitchen)      │ ──────► │  (Storage)  │
└─────────────────┘         └─────────────────┘         └─────────────┘
```

The UI doesn't talk to GitLab directly. Why?

1. **Security**: API hides GitLab credentials
2. **Business Logic**: API enforces rules (can't check out locked file)
3. **Abstraction**: If you switch from GitLab to GitHub, only the API changes
4. **Scalability**: 100 users share one connection to GitLab, not 100

This is called **Separation of Concerns** - each layer does one job well.

---

## Part 2: Understanding HTTP

### The Language of the Web

HTTP (HyperText Transfer Protocol) is how computers talk over the web. Every HTTP message has:

```
┌──────────────────────────────────────────┐
│ REQUEST                                  │
├──────────────────────────────────────────┤
│ Method:  GET, POST, PUT, DELETE, etc.    │
│ URL:     /api/files/12345                │
│ Headers: Content-Type, Authorization...   │
│ Body:    (optional) JSON data            │
└──────────────────────────────────────────┘

                    ▼

┌──────────────────────────────────────────┐
│ RESPONSE                                 │
├──────────────────────────────────────────┤
│ Status:  200 OK, 404 Not Found, etc.     │
│ Headers: Content-Type, etc.              │
│ Body:    JSON data                       │
└──────────────────────────────────────────┘
```

### HTTP Methods (Verbs)

| Method | Purpose | Example |
|--------|---------|---------|
| `GET` | Retrieve data | Get list of files |
| `POST` | Create new data | Upload a new file |
| `PUT` | Update existing data | Update file metadata |
| `DELETE` | Remove data | Delete a file |

This is called **REST** (Representational State Transfer) - a pattern for designing APIs.

### HTTP Status Codes

| Code | Meaning | When to use |
|------|---------|-------------|
| `200` | OK | Request succeeded |
| `201` | Created | New resource created |
| `400` | Bad Request | Client sent invalid data |
| `401` | Unauthorized | Not logged in |
| `403` | Forbidden | Logged in but not allowed |
| `404` | Not Found | Resource doesn't exist |
| `500` | Server Error | Something broke on our end |

---

## Part 3: Why FastAPI?

### Comparing Python Web Frameworks

| Framework | Speed | Learning Curve | Enterprise Features |
|-----------|-------|----------------|---------------------|
| Flask | Medium | Easy | Minimal - add yourself |
| Django | Medium | Steep | Full featured |
| **FastAPI** | **Fast** | **Medium** | **Modern, typed, auto-docs** |

FastAPI wins for our use case because:

1. **Async Support**: Handles 100+ users efficiently
2. **Type Hints**: Catches bugs before runtime
3. **Auto Documentation**: Generates Swagger/OpenAPI docs automatically
4. **Pydantic**: Validates request/response data
5. **Enterprise Ready**: Used by Microsoft, Netflix, Uber

---

## Part 4: Setting Up the Backend

### Step 4.1: Create the Backend Directory

Open your terminal in `C:\Users\g4m3r\MastercamPDM` and run:

```powershell
mkdir backend
cd backend
```

**Why a separate folder?** This is **monorepo structure** - keeping related projects together. Later we'll have:
```
MastercamPDM/
├── backend/     ← Python code
├── frontend/    ← React code
├── tutorials/   ← Learning materials
└── config/      ← Shared configuration
```

### Step 4.2: Create a Virtual Environment

```powershell
python -m venv venv
```

**What is a virtual environment?**

A virtual environment is an **isolated Python installation**. Think of it like a sandbox:

```
Your Computer's Python
├── numpy 1.24
├── pandas 2.0
└── (other stuff)

Project A's venv        Project B's venv
├── numpy 1.21          ├── numpy 1.26
├── fastapi             ├── django
└── (only what A needs) └── (only what B needs)
```

**Why do we need this?**

1. **Dependency Isolation**: Project A needs numpy 1.21, Project B needs 1.26
2. **Reproducibility**: Anyone can recreate your exact environment
3. **Clean Uninstall**: Delete the venv folder, everything's gone
4. **No Admin Rights**: Install packages without admin access

### Step 4.3: Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate
```

Your prompt should now show `(venv)` at the start:
```
(venv) PS C:\Users\g4m3r\MastercamPDM\backend>
```

**Software Engineering Principle: Environment Isolation**

> "Works on my machine" is not acceptable. Professional software must be reproducible. Virtual environments ensure anyone can recreate your exact setup.

### Step 4.4: Install FastAPI and Uvicorn

```powershell
pip install fastapi uvicorn
```

**What is Uvicorn?**

FastAPI is just code - it needs a **web server** to actually listen for HTTP requests. Uvicorn is that server:

```
Internet Request → Uvicorn (server) → FastAPI (your code) → Response
```

Uvicorn is an **ASGI server** (Asynchronous Server Gateway Interface). ASGI is the modern standard for Python web apps - it supports async/await, WebSockets, and handles concurrent connections efficiently.

### Step 4.5: Create requirements.txt

```powershell
pip freeze > requirements.txt
```

Now open `requirements.txt` and look at it. You'll see something like:
```
annotated-types==0.6.0
anyio==4.2.0
fastapi==0.109.0
...
```

**What is requirements.txt?**

This is the **dependency manifest** - a list of exactly what packages your project needs. When someone else wants to run your code, they do:

```powershell
pip install -r requirements.txt
```

And they get the **exact same versions** you have.

**Software Engineering Principle: Explicit Dependencies**

> Never assume packages are installed. Always declare what you need. This is part of the "Twelve-Factor App" methodology used by companies like Heroku and Netflix.

---

## Part 5: Your First FastAPI App

### Step 5.1: Create main.py

Create a new file: `backend/main.py`

Now, let's build it piece by piece. Type each section, read the explanation, then continue.

---

**Section 1: Imports**

```python
"""
MastercamPDM Backend API

This module is the entry point for the FastAPI application.
It defines the API endpoints that the React frontend will call.

Author: [Your Name]
Created: 2026-01-01
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
```

**What are these imports?**

- `FastAPI`: The main class that creates your API application
- `CORSMiddleware`: Security feature we'll explain in a moment

**What is that docstring at the top?**

This is a **module docstring** - documentation for the entire file. Every Python file should have one. It explains:
- What this file does
- Who wrote it
- When it was created

Tools like Sphinx can extract these into HTML documentation automatically.

---

**Section 2: Create the App**

```python
# =============================================================================
# Application Setup
# =============================================================================
# 
# FastAPI() creates an instance of the FastAPI application.
# This object is the "central hub" that:
#   - Registers all your API routes
#   - Configures middleware (request/response processing)
#   - Generates automatic documentation
#
# The parameters here are metadata for the auto-generated docs.
# =============================================================================

app = FastAPI(
    title="MastercamPDM API",
    description="Product Data Management for manufacturing files",
    version="0.1.0",
)
```

**What is `app`?**

This is your **application instance**. Everything in FastAPI attaches to this object. Think of it as the "main" object that orchestrates everything.

**Why version "0.1.0"?**

This is **Semantic Versioning** (SemVer):
- `MAJOR.MINOR.PATCH`
- `0.x.x` means "pre-release, not stable yet"
- `1.0.0` means "first stable release"

We're at 0.1.0 because we're just starting.

---

**Section 3: Configure CORS**

```python
# =============================================================================
# CORS (Cross-Origin Resource Sharing) Configuration
# =============================================================================
#
# BROWSERS BLOCK CROSS-ORIGIN REQUESTS BY DEFAULT.
#
# When your React app (http://localhost:5173) tries to call
# your API (http://localhost:8000), the browser blocks it because
# they're different "origins" (different ports = different origin).
#
# CORS headers tell the browser: "It's OK, I trust this origin."
#
# In production, you would restrict this to your actual domain.
# For development, we allow localhost origins.
# =============================================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite dev server
        "http://localhost:3000",  # Alternative port
    ],
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)
```

**What is CORS?**

CORS is a **browser security feature**. Without it, any website could make your browser call your bank's API while you're logged in. Scary!

The browser checks:
1. Is the request going to a different origin (domain, port, or protocol)?
2. If yes, does the server's response include CORS headers allowing it?
3. If no CORS headers, **block the request**.

**Why is this middleware?**

Middleware is code that runs **on every request**. It sits between the server and your route handlers:

```
Request → CORS Middleware → Your Route Handler → Response
                ↓
          Adds CORS headers to response
```

---

**Section 4: Your First Endpoint**

```python
# =============================================================================
# API Routes
# =============================================================================
#
# Routes are defined using "decorators" - the @app.get() syntax.
# A decorator modifies the function below it.
#
# @app.get("/api/health") means:
#   "When someone makes a GET request to /api/health, run this function"
# =============================================================================


@app.get("/api/health")
async def health_check():
    """
    Health check endpoint.
    
    Used to verify the API is running. Monitoring tools, load balancers,
    and the frontend can call this to check if the backend is alive.
    
    Returns:
        dict: Status information
    
    Example:
        GET /api/health
        Response: {"status": "healthy", "version": "0.1.0"}
    """
    return {
        "status": "healthy",
        "version": "0.1.0",
    }
```

**What is a decorator?**

In Python, decorators **modify functions**. The `@` syntax is shorthand:

```python
# These are equivalent:
@app.get("/api/health")
def health_check():
    pass

# Same as:
def health_check():
    pass
health_check = app.get("/api/health")(health_check)
```

The decorator **registers** this function with FastAPI so it knows to call it when `/api/health` is requested.

**What is `async`?**

`async` means this function can be **paused and resumed**. This is crucial for handling many users:

```
Without async (blocking):
User 1 request → [Wait for GitLab] → Response
User 2 request → [Wait for User 1 to finish] → Response  ← SLOW!

With async (non-blocking):
User 1 request → [Wait for GitLab...]
User 2 request → [Wait for GitLab...]  ← Both waiting simultaneously
User 1 ← Response
User 2 ← Response
```

For now, just use `async def` for all routes. We'll dive deeper when we hit GitLab integration.

**What's that docstring format?**

This is **Google-style docstring** format. It includes:
- Description of what the function does
- `Returns:` what data comes back
- `Example:` how to use it

Tools like Sphinx extract these into API documentation.

---

**Save the file!** Your complete `main.py` should now look like this:

```python
"""
MastercamPDM Backend API

This module is the entry point for the FastAPI application.
It defines the API endpoints that the React frontend will call.

Author: [Your Name]
Created: 2026-01-01
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# =============================================================================
# Application Setup
# =============================================================================

app = FastAPI(
    title="MastercamPDM API",
    description="Product Data Management for manufacturing files",
    version="0.1.0",
)

# =============================================================================
# CORS Configuration
# =============================================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =============================================================================
# API Routes
# =============================================================================


@app.get("/api/health")
async def health_check():
    """
    Health check endpoint.
    
    Returns:
        dict: Status information
    """
    return {
        "status": "healthy",
        "version": "0.1.0",
    }
```

---

## Part 6: Run and Test Your API

### Step 6.1: Start the Server

In your terminal (make sure venv is activated):

```powershell
cd C:\Users\g4m3r\MastercamPDM\backend
uvicorn main:app --reload
```

**What does this command mean?**

- `uvicorn`: The ASGI server
- `main:app`: Look in `main.py` for a variable called `app`
- `--reload`: Restart automatically when code changes (dev only!)

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
```

### Step 6.2: Test with curl

Open a **new terminal** (keep the server running) and run:

```powershell
curl http://localhost:8000/api/health
```

You should see:
```json
{"status":"healthy","version":"0.1.0"}
```

🎉 **Congratulations!** You just made your first API endpoint!

### Step 6.3: Explore the Auto-Generated Docs

FastAPI automatically creates interactive documentation. Open your browser to:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

Click on the `/api/health` endpoint, then "Try it out" and "Execute". This is **free documentation** just from writing good docstrings!

---

## Part 7: Version Control with Git

### Step 7.1: Initialize Git Repository

Go back to the **root** of your project:

```powershell
cd C:\Users\g4m3r\MastercamPDM
git init
```

### Step 7.2: Create .gitignore

Create a file called `.gitignore` in the project root:

```
# =============================================================================
# Python
# =============================================================================
# Virtual environment - never commit this!
# Each developer creates their own from requirements.txt
backend/venv/

# Python bytecode - generated automatically, not needed in repo
__pycache__/
*.py[cod]
*$py.class
*.so

# =============================================================================
# IDE / Editor
# =============================================================================
# Each developer has their own IDE settings
.idea/
.vscode/
*.swp
*.swo

# =============================================================================
# Environment Variables
# =============================================================================
# NEVER commit secrets! API keys, passwords, etc.
.env
.env.local
*.env

# =============================================================================
# Build Outputs
# =============================================================================
dist/
build/
*.egg-info/

# =============================================================================
# OS Files
# =============================================================================
.DS_Store
Thumbs.db
```

**Why .gitignore?**

Some files should **never** be in version control:
- `venv/`: Large, can be recreated with `pip install -r requirements.txt`
- `__pycache__/`: Python generates these, not source code
- `.env`: Contains secrets like API keys
- IDE settings: Personal preference, not project code

**Software Engineering Principle: Only Commit Source**

> Your repository should contain only what's needed to **build** the project, not the build artifacts themselves. Anyone should be able to clone your repo and recreate everything else.

### Step 7.3: Make Your First Commit

```powershell
git add .
git status
```

Check the status - make sure you see:
- `backend/main.py` ✓
- `backend/requirements.txt` ✓
- `.gitignore` ✓
- **NOT** `backend/venv/` (should be ignored)

Then commit:

```powershell
git commit -m "feat: initial FastAPI backend with health endpoint

- Set up FastAPI application with CORS
- Added /api/health endpoint for monitoring
- Created requirements.txt for dependencies
- Added .gitignore for Python projects"
```

**What's that commit message format?**

This is **Conventional Commits** - a standard for commit messages:

```
<type>: <short description>

<longer description if needed>
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `refactor`: Code change that doesn't add features or fix bugs
- `test`: Adding tests
- `chore`: Maintenance (updating dependencies, etc.)

**Why this format?**
- Automatic changelog generation
- Easier to scan history
- Clear communication with teammates
- Some tools auto-version based on commit types

---

## Part 8: What's Next?

In **Tutorial 2**, we'll:
1. Set up the React + Vite + Tailwind frontend
2. Call your `/api/health` endpoint from React
3. Display the response with dark mode styling
4. Learn about component-based architecture

---

## Summary: What You Learned

| Concept | What It Is | Why It Matters |
|---------|------------|----------------|
| **API** | Interface for code to talk to code | Separates frontend from backend |
| **HTTP** | Protocol for web communication | Standard everyone uses |
| **REST** | Pattern for API design | Predictable, standardized APIs |
| **FastAPI** | Python web framework | Fast, typed, enterprise-ready |
| **Virtual Environment** | Isolated Python installation | Reproducible environments |
| **CORS** | Browser security feature | Allows cross-origin requests |
| **async/await** | Non-blocking code | Handles concurrent users |
| **Decorators** | Function modifiers | Register routes elegantly |
| **Git** | Version control | Track changes, collaborate |
| **Conventional Commits** | Commit message standard | Clear history |

---

## Exercises (Optional)

1. **Add another endpoint**: Create `GET /api/version` that returns just `{"version": "0.1.0"}`
2. **Break something**: Remove the `@app.get` decorator and see what error you get
3. **Read the docs**: Go to https://fastapi.tiangolo.com/tutorial/ and skim the first 3 sections

---

**Next Tutorial**: [02-react-frontend.md](./02-react-frontend.md) (coming next!)
