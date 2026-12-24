# Authentication examples

These small local demos show signed JWTs and an OAuth2 password form. They are not production authentication systems.

## JWT header demo

```bash
uvicorn lessons.authentication.jwt_auth:app --reload
```

The login route accepts `username` and `password` as query parameters for simplicity. The demo credentials are `admin` / `1234`. Pass the returned token to `GET /secure` using the `token` header:

```bash
curl -H 'token: <access-token>' http://127.0.0.1:8000/secure
```

The token contains a subject and an expiration. The decoder verifies the signature and expiry.

## OAuth2 password flow demo

```bash
uvicorn lessons.authentication.oauth2_password_flow:app --reload
```

Use `/docs` to submit the login form (`admin` / `1234`) and authorize the bearer token for `GET /protected`. The token URL configured for the OpenAPI security scheme is `/login`.

## Production cautions

The examples use hard-coded keys, in-memory demo users, and intentionally simple credentials. A real service needs secret management, appropriate password storage, HTTPS, token lifecycle/revocation decisions, and a threat-reviewed authentication design. Never commit production secrets.
