"""Compatibility shim for Nose 1.3.7 on modern Python versions."""
import collections
import collections.abc

# Nose 1.3.7 still references collections.Callable, removed in Python 3.10.
if not hasattr(collections, "Callable"):
    collections.Callable = collections.abc.Callable
