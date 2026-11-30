set shell := ["powershell.exe", "-c"]

check:
    uv run ruff check
    uv run ruff format
    uv run ty check
    uv run usmlap load-all

precommit:
    uv run pre-commit run -a

test:
    uv run pytest

update-docs:
    mkdocs gh-deploy