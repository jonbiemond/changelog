run:
  uv run ./manage.py runserver

test:
  uv run pytest

format:
  uv run ruff format .
  uv run ruff check --fix .
  uv run djangofmt .
  uv run djangofmt check --fix .

check:
  uv run ruff check . 
  uv run djangofmt --check .
  uv run djangofmt check .

# Sets the version in pyproject.toml, commits it and pushes it with a matching tag, which publishes the release.
release version:
  uv version {{version}}
  sed -i "" -e 's/__version__ = "[0-9]*\.[0-9]*\.[0-9]*"/__version__ = "{{version}}"/' src/changelog/__init__.py
  git commit -m "Release {{version}}" pyproject.toml uv.lock src/changelog/__init__.py
  git tag {{version}}
  git push --atomic origin HEAD {{version}}
