- `uv init`
  - Initialize a new Python project with a `pyproject.toml` and managed virtual environment.

- `uv init --bare`
  - Create a minimal project scaffold without extra sample files; just the config.

- `uv add "fastapi[standard]"`
  - Add FastAPI with the “standard” extra (includes useful tools like the FastAPI CLI via fastapi-cli).

- `uv remove "fastapi[standard]"`
  - Remove FastAPI and update the lockfile accordingly.

- `uv run fastapi dev`
  - Run the FastAPI development server via the FastAPI CLI inside uv’s managed environment.

- `uv sync`
  - Sync the environment to the versions in `uv.lock`/`pyproject.toml` 
