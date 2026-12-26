"""Regression tests for the number of termites that fit on the grid."""

import pytest
from termites.model import TermiteModel


def test_full_grid():
    """Every termite starts in its own cell, even when the grid is full."""
    model = TermiteModel(num_termites=100, width=10, height=10)
    assert len({termite.cell for termite in model.agents}) == 100


@pytest.mark.parametrize("num_termites", [-1, 101])
def test_invalid_number_of_termites(num_termites):
    """A number of termites that can't fit raises a clear error."""
    with pytest.raises(ValueError, match="grid cells"):
        TermiteModel(num_termites=num_termites, width=10, height=10)
