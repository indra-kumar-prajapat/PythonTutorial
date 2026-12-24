# File uploads

FastAPI receives uploaded files as multipart form data. Install the project requirements (including `python-multipart`) before starting this lesson.

Run:

```bash
uvicorn lessons.file_uploads.file_upload:app --reload
```

Open `/docs`, expand `POST /upload`, choose a file, and submit. The example saves it in `uploads/` and exposes that directory under `/files`. The response contains a relative URL such as `/files/example.png`; with the default server, open `http://127.0.0.1:8000/files/example.png`.

The example reduces a supplied name to its filename component before saving. It is still intentionally simple: it has no size/type limits, access control, malware scanning, unique-name policy, or durable object storage. Do not expose it publicly without adding appropriate safeguards.
