import struct
import uuid

from dune_save_editor.save_locations import (
    detect_save_locations,
    steam_save_root,
    xbox_save_root,
)


def _string(text: str) -> bytes:
    return struct.pack("<i", len(text)) + text.encode("utf-16-le")


def _write_wgs_user(user_dir, files: dict[str, bytes]) -> dict[str, str]:
    """Build a containers.index + container.1 as the Xbox app writes; name -> blob."""
    folder_guid = uuid.uuid4()
    folder = user_dir / folder_guid.hex.upper()
    folder.mkdir(parents=True)
    entries = b""
    blobs = {}
    for name, data in files.items():
        guid = uuid.uuid4()
        blobs[name] = guid.hex.upper()
        (folder / blobs[name]).write_bytes(data)
        entries += name.encode("utf-16-le").ljust(128, b"\0") + guid.bytes_le * 2
    (folder / "container.1").write_bytes(struct.pack("<ii", 4, len(files)) + entries)
    index = struct.pack("<ii", 14, 1) + _string("") + _string("FuncomOsloAS.ProjectSeabass!Game")
    index += bytes(8 + 4) + _string("x") + bytes(8)
    index += _string("userdatastorage") * 2 + _string('"0x1"') + bytes([1]) + bytes(4)
    index += folder_guid.bytes_le + bytes(8 + 16)
    (user_dir / "containers.index").write_bytes(index)
    return blobs


def test_detects_steam_and_resolves_xbox_game_db_blob(tmp_path):
    steam_db = steam_save_root(tmp_path) / "76561198000000000" / "game.db"
    steam_db.parent.mkdir(parents=True)
    steam_db.write_bytes(b"SQLite format 3\0")
    user_dir = xbox_save_root(tmp_path) / "000900000ABCDEF0_000000000000000000000000ABCDEF01"
    blobs = _write_wgs_user(user_dir, {"game_prepatch.db": b"old", "game.db": b"SQLite format 3\0"})

    locations = detect_save_locations(tmp_path)

    assert locations["Steam"] == (steam_db.parent, steam_db)
    folder, xbox_db = locations["Xbox / Game Pass"]
    assert xbox_db.name == blobs["game.db"]
    assert folder == xbox_db.parent


def test_only_installed_versions_are_listed_and_bad_index_falls_back(tmp_path):
    assert detect_save_locations(tmp_path) == {}
    user_dir = xbox_save_root(tmp_path) / "user"
    user_dir.mkdir(parents=True)
    (user_dir / "containers.index").write_bytes(b"\x01")

    assert detect_save_locations(tmp_path) == {"Xbox / Game Pass": (xbox_save_root(tmp_path), None)}
