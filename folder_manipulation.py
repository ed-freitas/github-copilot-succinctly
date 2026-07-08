import shutil
from pathlib import Path

from base_path_manipulator import BasePathManipulator, PathLike


class FolderManipulator(BasePathManipulator):
    """Manipulate folders using copy, move, rename, and delete operations."""

    def _resolve_target(self, destination: PathLike) -> Path:
        target = Path(destination)
        if target.exists() and target.is_dir():
            return target / self.path.name
        return target

    def copy(self, destination: PathLike) -> Path:
        target = self._resolve_target(destination)
        try:
            shutil.copytree(self.path, target)
        except (FileNotFoundError, FileExistsError, PermissionError, OSError) as exc:
            raise RuntimeError(f"Failed to copy folder: {exc}") from exc
        return target

    def move(self, destination: PathLike) -> Path:
        target = self._resolve_target(destination)
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(self.path), str(target))
        except (FileNotFoundError, FileExistsError, PermissionError, OSError) as exc:
            raise RuntimeError(f"Failed to move folder: {exc}") from exc
        self.path = target
        return target

    def rename(self, new_name: str) -> Path:
        new_path = self.path.with_name(new_name)
        try:
            self.path.rename(new_path)
        except (FileNotFoundError, PermissionError, OSError) as exc:
            raise RuntimeError(f"Failed to rename folder: {exc}") from exc
        self.path = new_path
        return self.path

    def delete(self) -> None:
        try:
            if self.path.exists() and self.path.is_dir():
                shutil.rmtree(self.path)
        except (FileNotFoundError, PermissionError, OSError) as exc:
            raise RuntimeError(f"Failed to delete folder: {exc}") from exc
