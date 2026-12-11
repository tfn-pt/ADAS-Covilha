test:
	python -m pytest -q tests
budget:
	python -c "import pathlib; r=pathlib.Path('.'); print(round(sum(f.stat().st_size for f in r.rglob('*') if f.is_file())/1e9,2),'GB')"
