test:
	poetry run pytest --cov --cov-report=html
	poetry run behave
