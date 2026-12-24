# Dependency injection

FastAPI's `Depends` declares a value that a route needs. FastAPI resolves the dependency for the request, validates its inputs, and passes its result into the path operation.

Run the example:

```bash
uvicorn lessons.dependencies.dependency_injection:app --reload
```

The `verify_token` dependency reads the `token` request header and raises `HTTPException(401)` unless it matches the local demonstration value. Try:

```bash
curl -H 'token: mysecrettoken' http://127.0.0.1:8000/secure-data
```

Without the header, the route returns an unauthorized response. `Depends(verify_token)` keeps the check outside the endpoint and makes the result available as its `user` argument.

The token is hard-coded only to keep the lesson short. Do not use this pattern as a production authentication system; see `lessons/authentication/` for the separate token demonstrations.
