"""Numerical helpers for DSPlingo examples."""

import numpy as np


def wrap(cycles, start):
    """Return the equivalent phase in [start, start + 1)."""
    stop = start + 1
    # Subtracting start can round an interior sample onto the next cycle.
    inside = (cycles >= start) & (cycles < stop)
    wrapped = cycles - np.floor(cycles - start)
    wrapped = np.where(wrapped < start, wrapped + 1, wrapped)
    # A tiny negative residual can round up to the excluded endpoint.
    wrapped = np.where(wrapped >= stop, start, wrapped)
    return np.where(inside, cycles, wrapped)[()]


def peak(y, x):
    """Return the lag and the correlation sum where its magnitude is largest."""
    correlation = np.correlate(y, x, mode="full")
    index = int(np.argmax(np.abs(correlation)))
    return index - (len(x) - 1), correlation[index]
