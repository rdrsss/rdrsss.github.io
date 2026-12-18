.PHONY: help setup serve build render lint check links format clean
BIN := node_modules/.bin
FORMAT_FILES := assets/site.css data/*.json package.json .htmlvalidate.json .stylelintrc.json .markdownlint-cli2.jsonc

help:
	@echo "make setup | serve | build | lint | check | links | format | clean"

setup:
	npm ci --ignore-scripts --no-audit --no-fund

serve:
	hugo server --buildDrafts

build:
	hugo --panicOnWarning --minify --cleanDestinationDir

# Validate unminified HTML so diagnostics have usable line numbers.
render:
	hugo --panicOnWarning --destination .check --cleanDestinationDir

lint: render
	$(BIN)/stylelint 'assets/**/*.css'
	$(BIN)/markdownlint-cli2 'content/**/*.md' README.md
	$(BIN)/html-validate '.check/**/*.html'
	$(BIN)/prettier --check $(FORMAT_FILES)

check: lint
	$(MAKE) build
	python3 scripts/check_site.py public

links: render
	python3 scripts/check_site.py .check --external

format:
	$(BIN)/prettier --write $(FORMAT_FILES)

clean:
	rm -rf -- public .check
