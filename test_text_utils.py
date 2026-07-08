import pytest
from text_utils import extract_domain, slugify


class TestExtractDomain:
    def test_standard_url(self):
        assert extract_domain("https://www.github.com/features") == "github.com"

    def test_url_with_subdomain(self):
        assert extract_domain("https://docs.python.org/3/library/") == "docs.python.org"

    def test_url_without_www(self):
        assert extract_domain("http://example.com") == "example.com"

    def test_invalid_url_returns_none(self):
        assert extract_domain("not-a-valid-url") is None

    def test_empty_string_returns_none(self):
        assert extract_domain("") is None


class TestSlugify:
    def test_basic_string(self):
        assert slugify("Hello World") == "hello-world"

    def test_string_with_special_characters(self):
        assert slugify("GitHub Copilot: A Review!") == "github-copilot-a-review"

    def test_string_with_multiple_spaces(self):
        assert slugify("too   many   spaces") == "too-many-spaces"

    def test_already_lowercase(self):
        assert slugify("already lowercase") == "already-lowercase"