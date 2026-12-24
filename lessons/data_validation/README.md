# Data validation with Pydantic

FastAPI uses Pydantic models to parse and validate request bodies and generate JSON schemas.

## Nested request body

Run:

```bash
uvicorn lessons.data_validation.nested_models:app --reload
```

Send `POST /create-user` with:

```json
{
  "name": "Asha",
  "age": 28,
  "address": {
    "city": "Pune",
    "pincode": 411001
  }
}
```

`Address` is a model embedded in `User`; an invalid or missing required field produces a validation response. Visit `/docs` to inspect the generated schema.

## Standalone model parsing

Run `python -m lessons.data_validation.pydantic_models`. The script constructs a Pydantic `User` from a dictionary, demonstrating coercion of compatible input values (such as a numeric string to an integer) and parsing a datetime string.

## Practice

Add a field with a default, change a field's type, and inspect how model parsing changes. Use explicit optional types when `None` is valid; a default value and a nullable type express different ideas.
