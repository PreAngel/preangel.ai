.PHONY: build serve test

build:
	cd docs && bundle exec jekyll build

serve:
	cd docs && bundle exec jekyll serve

test: build
	ruby tests/check_schedule.rb
	python3 tests/check_site.py
	python3 tests/check_reading.py $(if $(CHROMIUM),--chromium "$(CHROMIUM)")
	@set -eu; preview=$$(mktemp -d); trap 'rm -rf "$$preview"' EXIT; \
	(cd docs && bundle exec jekyll build --future --destination "$$preview"); \
	python3 tests/check_site.py "$$preview" --future
