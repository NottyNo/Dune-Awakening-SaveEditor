"""Find the game.db of the Steam and the Xbox (Game Pass / Microsoft Store) versions.

Steam keeps a plain file at
  %LOCALAPPDATA%\\DuneSandbox\\Saved\\Cloud\\PlayerClientStorage\\FLS_retail\\<id>\\game.db
The Xbox app stores saves in a "wgs" container under
  %LOCALAPPDATA%\\Packages\\FuncomOsloAS.ProjectSeabass_pkaskhy6cdq4g\\SystemAppData\\wgs\\<user>\\
where every file is renamed to a GUID with no extension. containers.index and each
container.N map those GUIDs back to names, so we read them to find game.db. The file
itself is the same SQLite database as on Steam.
"""

from __future__ import annotations

import os
import struct
import uuid
from pathlib import Path
from typing import BinaryIO

XBOX_PACKAGE = "FuncomOsloAS.ProjectSeabass_pkaskhy6cdq4g"


def local_app_data() -> Path:
    return Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))


def steam_save_root(local: Path) -> Path:
    return local / "DuneSandbox" / "Saved" / "Cloud" / "PlayerClientStorage" / "FLS_retail"


def xbox_save_root(local: Path) -> Path:
    return local / "Packages" / XBOX_PACKAGE / "SystemAppData" / "wgs"


def _newest(paths: list[Path]) -> Path | None:
    return max(paths, key=lambda path: path.stat().st_mtime, default=None)


def find_steam_game_db(root: Path) -> Path | None:
    if not root.is_dir():
        return None
    return _newest([path for path in root.glob("*/game.db") if path.is_file()])


def _utf16(handle: BinaryIO, length: int | None = None) -> str:
    if length is None:
        (length,) = struct.unpack("<i", handle.read(4))
    return handle.read(length * 2).decode("utf-16-le").rstrip("\0")


def _container_game_dbs(user_dir: Path) -> list[Path]:
    found = []
    with (user_dir / "containers.index").open("rb") as index:
        index.read(4)
        (count,) = struct.unpack("<i", index.read(4))
        _utf16(index)
        _utf16(index)
        index.read(8 + 4)
        _utf16(index)
        index.read(8)
        for _ in range(count):
            name = _utf16(index)
            _utf16(index)
            _utf16(index)
            number = index.read(1)[0]
            index.read(4)
            folder = user_dir / uuid.UUID(bytes_le=index.read(16)).hex.upper()
            index.read(8 + 16)
            if name.casefold() != "userdatastorage":
                continue
            container = folder / f"container.{number}"
            if not container.is_file():
                continue
            with container.open("rb") as entries:
                entries.read(4)
                (files,) = struct.unpack("<i", entries.read(4))
                for _ in range(files):
                    file_name = _utf16(entries, 64)
                    guids = {uuid.UUID(bytes_le=entries.read(16)) for _ in range(2)}
                    if file_name.casefold() == "game.db":
                        found += [folder / guid.hex.upper() for guid in guids]
    return [path for path in found if path.is_file()]


def find_xbox_game_db(root: Path) -> Path | None:
    """The newest game.db blob of any Xbox user, or None if it can't be resolved."""
    if not root.is_dir():
        return None
    found = []
    for user_dir in root.iterdir():
        if (user_dir / "containers.index").is_file():
            try:
                found += _container_game_dbs(user_dir)
            except (OSError, struct.error, ValueError, IndexError):
                continue  # Unknown index layout: the caller falls back to browsing the folder.
    return _newest(found)


def detect_save_locations(local: Path | None = None) -> dict[str, tuple[Path, Path | None]]:
    """Platform label -> (folder to start browsing in, game.db if found), for installed versions."""
    local = local or local_app_data()
    locations = {}
    for label, root, find in (
        ("Steam", steam_save_root(local), find_steam_game_db),
        ("Xbox / Game Pass", xbox_save_root(local), find_xbox_game_db),
    ):
        if root.is_dir():
            game_db = find(root)
            locations[label] = (game_db.parent if game_db else root, game_db)
    return locations
