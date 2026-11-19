"""Unit tests for the ``usmlap.car_data.io`` module."""

from pathlib import Path

import pytest

from usmlap.car_data.data import CarData, DataChannel
from usmlap.car_data.io import CarDataFileFormat, JsonFileFormat

TEST_DATA_FOLDER = Path(r"tests/assets/car_data")


@pytest.fixture
def car_data() -> CarData:
    return CarData(
        {
            "channel_1": DataChannel.from_tuples(
                [(0, 0), (1, 2), (2, 4), (4, 8)]
            ),
            "channel_2": DataChannel.from_tuples([(0, 0)]),
            "channel_3": DataChannel.from_tuples([]),
        }
    )


FILE_FORMATS: dict[CarDataFileFormat, str] = {
    JsonFileFormat: "test_car_data.json"
}


def test_io_round_trip(car_data: CarData, tmp_path: Path):
    for format, filename in FILE_FORMATS.items():
        filepath = tmp_path / filename
        format.write(car_data, filepath)
        reconstructed_data = format.read(filepath)
        assert reconstructed_data == car_data
