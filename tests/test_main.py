"""Tests for the main module."""

from starter.main import greet


def test_greet_default():
    assert greet() == "Hello, World!"


def test_greet_with_name():
    assert greet("ContextBus") == "Hello, ContextBus!"
