.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1430 demo
grafico:
	./bin/ara1430 grafico assets/grafico.svg
serve:
	./bin/ara1430 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1430 grafico /tmp/ara1430-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1430-grafico-check.svg
	./bin/ara1430 demo > /dev/null
	./bin/ara1430 design exemplo/habitat.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
