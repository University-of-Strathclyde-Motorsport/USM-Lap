"""Functions for loading and saving testing data."""

import json
from pathlib import Path
from typing import Protocol

from pydantic import TypeAdapter

from usmlap.car_data.data import CarData, DataChannel


class CarDataFileFormat(Protocol):
    """Protocol for test data formats."""

    @staticmethod
    def read(filepath: Path) -> CarData:
        """Read data from a file."""

    @staticmethod
    def write(data: CarData, filepath: Path) -> None:
        """Write data to a file."""


type TimestampedValue[T] = tuple[float, T]
type TimestampedData[T] = list[TimestampedValue[T]]
type TestingDataJsonStructure = dict[str, TimestampedData[float]]
_JSON_TYPE_ADAPTER = TypeAdapter(TestingDataJsonStructure)


class JsonFileFormat(CarDataFileFormat):
    """Json test data file format."""

    @staticmethod
    def read(filepath: Path) -> CarData:
        json_str = filepath.read_text()
        json_data = _JSON_TYPE_ADAPTER.validate_json(json_str)
        channels = {
            name: DataChannel.from_tuples(data)
            for name, data in json_data.items()
        }
        return CarData(channels)

    @staticmethod
    def write(data: CarData, filepath: Path) -> None:
        json_data = {
            name: channel.as_tuples() for name, channel in data.channels.items()
        }
        with open(filepath, "w") as file:
            json.dump(json_data, file)
