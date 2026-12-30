.PHONY: lint format typecheck test-py test-cpp test

lint:
	uv run ruff check .

format:
	uv run ruff format .

typecheck:
	uv run mypy notes algorithms platforms/leetcode/python tests/python

test-py:
	uv run pytest tests/python tests/sql

test-cpp:
	@for f in tests/cpp/*.cpp; do [ -e "$$f" ] || continue; clang++ -std=c++20 "$$f" -o /tmp/test_cpp_bin && /tmp/test_cpp_bin; done

test: test-py test-cpp
