set shell := ["powershell.exe", "-c"]

precommit:
    uv run pre-commit run -a

test:
    uv run pytest