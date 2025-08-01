# test_smoother.py

import pytest
from smoother import EMASmoother

def test_ema_smoothing():
    smoother = EMASmoother(alpha=0.5, num_keypoints=2)

    # Initial frame (no smoothing applied yet)
    keypoints1 = [(0, 0, 0, 1), (1, 1, 1, 1)]
    result1 = smoother.smooth(keypoints1)
    assert result1 == keypoints1

    # Second frame (should be smoothed)
    keypoints2 = [(2, 2, 2, 1), (3, 3, 3, 1)]
    result2 = smoother.smooth(keypoints2)

    # Expected EMA: 0.5 * current + 0.5 * previous
    expected2 = [
        (0.5 * 2 + 0.5 * 0, 0.5 * 2 + 0.5 * 0, 0.5 * 2 + 0.5 * 0, 1.0),
        (0.5 * 3 + 0.5 * 1, 0.5 * 3 + 0.5 * 1, 0.5 * 3 + 0.5 * 1, 1.0)
    ]
    for r, e in zip(result2, expected2):
        for rv, ev in zip(r, e):
            assert abs(rv - ev) < 1e-6  # floating point tolerance
