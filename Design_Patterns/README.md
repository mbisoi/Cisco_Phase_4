# Design Patterns

- `singleton/main.py`: one shared instance within a single Python process. Separate worker processes have separate instances.
- `factory/factory_demo.py`: a simple factory selects a repository implementation; the implementations return dummy data only.
- `mvc/`: FastAPI controller, in-memory model, and Jinja2 HTML view.

Install dependencies with `python -m pip install -r Design_Patterns/requirements.txt`. Run from `phase4`:

```bash
uvicorn Design_Patterns.singleton.main:app --reload --port 8000
uvicorn Design_Patterns.factory.main:app --reload --port 8001
uvicorn Design_Patterns.mvc.main:app --reload --port 8002
```
