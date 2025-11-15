
setup:
	uv sync 
	uv tool install mypy
	uv run pre-commit install
	uv run pre-commit run

unsetup: 
	uv run pre-commit uninstall
	uv run pre-commit clean

run-all:
	uv run __main__.py

run-tests:
	pytest check ./tests
