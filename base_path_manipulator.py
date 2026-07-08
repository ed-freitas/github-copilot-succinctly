from abc import ABC, abstractmethod
from pathlib import Path
from typing import Union

PathLike = Union[str, Path]


class BasePathManipulator(ABC):
    """Abstract base class for file and folder manipulation operations."""

    def __init__(self, path: PathLike):
        self.path = Path(path)

    @property
    def exists(self) -> bool:
        return self.path.exists()

    @abstractmethod
    def copy(self, destination: PathLike) -> Path:
        """Copy the path to the given destination."""

    @abstractmethod
    def move(self, destination: PathLike) -> Path:
        """Move the path to the given destination."""

    @abstractmethod
    def rename(self, new_name: str) -> Path:
        """Rename the path with a new name."""

    @abstractmethod
    def delete(self) -> None:
        """Delete the path."""
