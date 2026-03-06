"""
Unit and regression test for the diatomic package.
"""

# Import package, test suite, and other packages as needed
import sys

import pytest

import diatomic


def test_diatomic_imported():
    """Sample test, will always pass so long as import statement worked."""
    assert "diatomic" in sys.modules
