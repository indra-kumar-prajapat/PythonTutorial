# Error handling

FastAPI's `HTTPException` is appropriate for common HTTP errors. A custom exception is useful when application-specific failures need a consistent HTTP response.

Run:

```bash
uvicorn lessons.error_handling.custom_exceptions:app --reload
```

`UserNotFoundException` carries the requested name. The registered exception handler translates it into a JSON 404 response:

- `GET /user/mohit` returns the matching demo user.
- `GET /user/asha` raises the custom exception and returns a not-found message.

The handler uses `Request` because FastAPI provides it to registered exception handlers. Keep the error response shape consistent across endpoints in a real API.
