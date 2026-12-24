# Middleware and CORS

Middleware runs around requests and responses, making it suitable for cross-cutting behavior such as timing or request logging.

## Request timing

```bash
uvicorn lessons.middleware.request_timing:app --reload
```

The HTTP middleware records a start time, awaits the downstream handler with `call_next`, and logs elapsed time and request path before returning the response.

## CORS

The root entry point and `cors_api.py` expose the same CORS lesson:

```bash
uvicorn main:app --reload
# or
uvicorn lessons.middleware.cors_api:app --reload
```

CORS is a browser policy that controls which origins may read responses. The example allows `http://localhost:5173`; update the configured origins to match a frontend you control. CORS is not authentication and does not prevent non-browser clients from making requests.

## Practice

Send several requests and observe the timing log. For CORS, test from a browser frontend on an allowed origin, then change the origin and observe the browser's preflight/response behavior.
