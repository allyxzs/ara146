.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara146 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara146 demo

grafico:
	./bin/ara146 grafico assets/grafico.svg

serve:
	./bin/ara146 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara146 grafico /tmp/grafico-146.svg
	diff assets/grafico.svg /tmp/grafico-146.svg
	./bin/ara146 demo > /dev/null
	./bin/ara146 analisar exemplo/caso.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
