"""Tests for TaskManager."""

import pytest

from queen_bee.tasks import TaskManager


@pytest.fixture
def mgr():
    return TaskManager()


def test_add_and_list(mgr):
    mgr.add("Buy groceries", priority=1)
    mgr.add("Reply to emails", priority=3)
    mgr.add("Read book", priority=0)
    pending = mgr.list_pending()
    assert [t.title for t in pending] == ["Reply to emails", "Buy groceries", "Read book"]


def test_complete_removes_from_pending(mgr):
    mgr.add("Write tests", priority=2)
    assert mgr.complete("Write tests")
    assert mgr.list_pending() == []


def test_complete_partial_match(mgr):
    mgr.add("Deploy to production", priority=5)
    assert mgr.complete("deploy")


def test_complete_nonexistent(mgr):
    assert not mgr.complete("does not exist")


def test_default_priority_order(mgr):
    mgr.add("Low", priority=0)
    mgr.add("High", priority=10)
    mgr.add("Medium", priority=5)
    titles = [t.title for t in mgr.list_pending()]
    assert titles == ["High", "Medium", "Low"]
