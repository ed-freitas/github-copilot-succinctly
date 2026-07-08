import shutil
from pathlib import Path

from base_path_manipulator import BasePathManipulator, PathLike


class FileManipulator(BasePathManipulator):
    """Manipulate files using copy, move, rename, and delete operations."""

    def copy(self, destination: PathLike) -> Path:
        target = Path(destination)
        if target.exists() and target.is_dir():
            target = target / self.path.name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(self.path, target)
        return target

    def move(self, destination: PathLike) -> Path:
        target = Path(destination)
        if target.exists() and target.is_dir():
            target = target / self.path.name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(self.path), str(target))
        self.path = target
        return target

    def rename(self, new_name: str) -> Path:
        new_path = self.path.with_name(new_name)
        self.path.rename(new_path)
        self.path = new_path
        return self.path

    def delete(self) -> None:
        if self.path.exists() and self.path.is_file():
            self.path.unlink()
