# FastAPI fundamentals

Each module below creates a separate FastAPI application. Start one at a time from the repository root:

```bash
uvicorn lessons.fastapi_basics.routing:app --reload
```

Then visit `http://127.0.0.1:8000/docs` to call the endpoints interactively.

## Lessons

- `routing.py`: path operations, path parameters, and query parameters. Try `/users?user_id=42` and `/items?name=pen&price=4`.
- `user_crud.py`: request models and basic in-memory create/update operations. The list resets when the process restarts; its numeric ID is a zero-based list index.
- `todo_api.py`: create, list, fetch, update, and delete in-memory todo items. POST `/create-todo` accepts `{ "id": 1, "title": "Learn FastAPI", "completed": false }`.
- `status_codes.py`: custom status codes and `HTTPException`. `GET /users/999` demonstrates a not-found response.
- `async_endpoints.py`: an `async def` endpoint and `await asyncio.sleep`. Use `await` for asynchronous I/O rather than blocking the event loop.

## Suggested practice sequence

1. Start with `routing.py`; identify which arguments come from the URL path and which come from the query string.
2. Use `/docs` to send requests and inspect generated schemas.
3. Move on to the request-body examples and compare their validation with query parameters.
4. Observe response status codes in the interactive docs or browser network tools.
5. Compare ordinary `def` endpoints with the async example; async is most useful when awaited operations are non-blocking.

These examples are teaching material rather than a production service. In-memory state is process-local and has no persistence.
