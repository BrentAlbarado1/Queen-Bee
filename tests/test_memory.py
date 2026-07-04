"""Tests for Memory."""

import pytest

from queen_bee.memory import Memory


@pytest.fixture
def mem():
    return Memory()


def test_add_and_list(mem):
    mem.add("Hello world")
    mem.add("Buy milk")
    assert len(mem.list_all()) == 2


def test_search_returns_matches(mem):
    mem.add("Meeting with Alice at noon")
    mem.add("Call Bob tomorrow")
    mem.add("Buy apples")
    results = mem.search("alice")
    assert len(results) == 1
    assert "Alice" in results[0]["text"]


def test_search_case_insensitive(mem):
    mem.add("UPPERCASE NOTE")
    assert mem.search("uppercase")


def test_search_no_match(mem):
    mem.add("Nothing relevant here")
    assert mem.search("xyzzy") == []
