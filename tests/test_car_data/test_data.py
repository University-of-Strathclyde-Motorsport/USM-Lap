"""Unit tests for the ``usmlap.car_data.data`` module."""

import math

import pytest

from usmlap.car_data.data import CarData, DataChannel

CHANNEL_1 = DataChannel.from_tuples([(0, 0), (1, 2), (2, 4), (4, 8)])
CHANNEL_2 = DataChannel.from_tuples([(0, 0)])
CHANNEL_3 = DataChannel.from_tuples([])

DATA = CarData(
    {
        "channel_1": CHANNEL_1,
        "channel_2": CHANNEL_2,
        "channel_3": CHANNEL_3,
    }
)


def test_channel_size_mismatch_raises_error():
    with pytest.raises(ValueError):
        DataChannel.from_lists([1, 2, 3], [1, 2])


def test_channel_names():
    assert "channel_1" in DATA
    assert "channel_x" not in DATA
    assert DATA.list_channels() == ["channel_1", "channel_2", "channel_3"]


def test_channel_start_and_end_times():
    assert CHANNEL_1.start_time == 0
    assert CHANNEL_1.end_time == 4
    assert math.isnan(CHANNEL_3.start_time)
    assert math.isnan(CHANNEL_3.end_time)


def test_channel_as_tuples():
    assert CHANNEL_1.as_tuples() == [(0, 0), (1, 2), (2, 4), (4, 8)]


def test_start_and_end_times():
    assert DATA.start_time == 0
    assert DATA.end_time == 4
