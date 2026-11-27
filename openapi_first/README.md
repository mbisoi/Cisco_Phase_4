# OpenAPI-First Employee API

`openapi.yaml` defines the contract before the implementation. `main.py` is a compact FastAPI implementation aligned with that contract; FastAPI also publishes interactive docs at `/docs`.

From `phase4`:

```bash
python -m pip install -r openapi_first/requirements.txt
uvicorn openapi_first.main:app --reload
```

The attachment's Docker OpenAPI Generator workflow can be used to generate a server skeleton from the contract. This sample keeps a hand-written implementation so it runs without Docker; the in-memory data resets on restart.
