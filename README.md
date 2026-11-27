"# Fastapi-The-Complete-Course"

Course and code created by: Eric Roby

## Run Exercise 1 with uv

From the repository root, create the `.venv` environment and install the dependencies:

```bash
uv sync
```

Start the app with automatic reload:

```bash
uv run uvicorn Exercise_1.todo:app --reload
```

Open http://127.0.0.1:8000/docs for the interactive API documentation.

`uv run` uses `.venv` automatically. To activate it manually on Linux or macOS:

```bash
source .venv/bin/activate
```
