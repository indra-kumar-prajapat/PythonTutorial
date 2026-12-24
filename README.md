# Python and FastAPI Learning Project

A collection of small, independent examples for learning Python and FastAPI. The lesson modules each define their own `app` where applicable; they are intentionally not combined into one production API.

## Requirements

- Python 3.10 or newer (`|` union type annotations are used)
- `pip`

## Set up a virtual environment

Run these commands from the repository root.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, use the Python executable inside `.venv` directly or follow your organization's PowerShell policy.

In VS Code, run **Python: Select Interpreter** from the Command Palette and choose the interpreter inside `.venv` so Pylance and the integrated terminal use the installed project dependencies.

## Run the default example

The root `main.py` exposes the CORS demonstration:

```bash
uvicorn main:app --reload
```

Open <http://127.0.0.1:8000/> for the example response and <http://127.0.0.1:8000/docs> for interactive API documentation. The sample frontend origin allowed by CORS is `http://localhost:5173`.

## Run another API lesson

Stop the currently running server, then run one module at a time from the repository root:

```bash
uvicorn lessons.fastapi_basics.routing:app --reload
```

Use the lesson table below to start other FastAPI examples. Python-only examples can be run with `python -m lessons.python_basics.common`.

| Topic | Lesson module |
| --- | --- |
| Routes and parameters | `lessons.fastapi_basics.routing` |
| Nested request models | `lessons.data_validation.nested_models` |
| Pydantic parsing | `lessons.data_validation.pydantic_models` (standalone script) |
| In-memory user CRUD | `lessons.fastapi_basics.user_crud` |
| In-memory todo CRUD | `lessons.fastapi_basics.todo_api` |
| HTTP status codes | `lessons.fastapi_basics.status_codes` |
| Dependencies | `lessons.dependencies.dependency_injection` |
| Request timing middleware | `lessons.middleware.request_timing` |
| CORS | `lessons.middleware.cors_api` |
| Async endpoint | `lessons.fastapi_basics.async_endpoints` |
| Custom exceptions | `lessons.error_handling.custom_exceptions` |
| SQLite / SQLAlchemy | `lessons.database.sqlite_intro`, `lessons.database.sqlalchemy_setup`, `lessons.database.todo_crud` |
| Uploads | `lessons.file_uploads.file_upload` |
| JWT / OAuth2 | `lessons.authentication.jwt_auth`, `lessons.authentication.oauth2_password_flow` |

For example:

```bash
uvicorn lessons.database.todo_crud:app --reload
```

Each topic folder has a `README.md` with concepts, request examples, and lesson-specific notes.

## Project layout

```text
lessons/
  authentication/    # JWT and OAuth2 examples
  data_validation/   # Pydantic request models
  database/          # SQLite and SQLAlchemy examples
  dependencies/      # Dependency injection
  error_handling/    # Custom exception handling
  fastapi_basics/    # Routing, CRUD, status codes, async
  file_uploads/      # Upload and static file serving
  middleware/        # CORS and request timing
  python_basics/     # Core Python examples
requirements.txt
main.py              # Root entry point for the CORS lesson
```

## Learning notes

- The in-memory examples lose data when the server restarts.
- Database examples use `test.db` in the current working directory. Keep commands rooted at this project directory.
- Authentication examples use hard-coded demo credentials and keys; they are for local learning only.
- The upload example serves uploaded files publicly for demonstration. Do not expose it as-is in production.
- Deactivate the virtual environment with `deactivate`.
