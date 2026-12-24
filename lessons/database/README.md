# SQLite and SQLAlchemy

These lessons move from direct SQLite access to SQLAlchemy sessions and CRUD endpoints. Run commands from the repository root; the database examples use `./test.db`.

## Direct SQLite connection

```bash
uvicorn lessons.database.sqlite_intro:app --reload
```

The module connects with Python's built-in `sqlite3` library and creates a `todos` table if needed. This is useful for understanding connections, cursors, SQL statements, and commits.

## SQLAlchemy setup

```bash
uvicorn lessons.database.sqlalchemy_setup:app --reload
```

`sqlalchemy_setup.py` demonstrates an engine, declarative model, table creation, and a generator dependency that closes a session after the request.

## Todo CRUD

```bash
uvicorn lessons.database.todo_crud:app --reload
```

Try these routes in `/docs`:

- `POST /todos?title=Read`
- `GET /todos`
- `GET /todos/{todo_id}`
- `PUT /todos/{todo_id}?title=Read%20more`
- `DELETE /todos/{todo_id}`

The `get_db` dependency provides a session to each endpoint. Create, commit, refresh, query, update, and delete operations use that session. The same SQLite file can be shared by these example modules, so existing database contents may affect results.

## Practice

Add a typed Pydantic request model for creating a todo, then use it in the POST route. Consider transaction error handling and migrations before using a schema in a real application.
