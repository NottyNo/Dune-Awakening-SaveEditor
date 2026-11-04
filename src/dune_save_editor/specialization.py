"""Specialization tracks: XP curves, keystone perks and passive bonuses (from FModel exports)."""

from __future__ import annotations

import bisect
import json
import re
from dataclasses import dataclass
from importlib.resources import files
from pathlib import Path
from typing import Any

SPECIALIZATION_CATALOG_FORMAT_VERSION = 1


@dataclass(frozen=True, slots=True)
class Perk:
    perk_id: str
    level: int
    cost: int
    effects: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Passive:
    name: str
    percentage: bool
    decimals: int
    points: tuple[tuple[float, float], ...]  # (level, value) linear curve keys

    def value_at(self, level: float) -> float:
        times = [t for t, _ in self.points]
        if level <= times[0]:
            return self.points[0][1]
        if level >= times[-1]:
            return self.points[-1][1]
        i = bisect.bisect_right(times, level)
        (t0, v0), (t1, v1) = self.points[i - 1], self.points[i]
        return v0 + (v1 - v0) * (level - t0) / (t1 - t0)

    def text_at(self, level: float) -> str:
        value = self.value_at(level) * (100 if self.percentage else 1)
        return f"{value:.{self.decimals}f}{'%' if self.percentage else ''} {self.name}"


@dataclass(frozen=True, slots=True)
class Track:
    name: str
    xp_curve: tuple[int, ...]  # cumulative XP required to reach each level (index = level)
    passives: tuple[Passive, ...]
    perks: tuple[Perk, ...]

    @property
    def max_level(self) -> int:
        return len(self.xp_curve) - 1

    def xp_for_level(self, level: int) -> int:
        return self.xp_curve[max(0, min(level, self.max_level))]

    def level_for_xp(self, xp: int) -> int:
        return max(0, bisect.bisect_right(self.xp_curve, xp) - 1)

    def perks_up_to(self, level: float) -> list[Perk]:
        return [perk for perk in self.perks if perk.level <= level]


def _export(payload: Any) -> dict[str, Any]:
    return payload[0] if isinstance(payload, list) else payload


def _read(path: Path) -> dict[str, Any]:
    return _export(json.loads(path.read_text(encoding="utf-8"))).get("Properties", {})


def _asset_name(reference: Any) -> str:
    path = reference.get("AssetPathName") or reference.get("ObjectPath") or ""
    return path.rsplit("/", 1)[-1].split(".")[0]


def _label(attribute: dict[str, Any]) -> str:
    name = attribute["m_Name"].get("LocalizedString") or attribute["m_Name"]["SourceString"]
    return str(name).strip(" :")


def _number(value: float, attribute: dict[str, Any]) -> str:
    shown = value - (1 if attribute.get("m_bShouldSubtractOne") else 0)
    shown *= attribute.get("m_ValueMultiplier", 1.0) * (100 if attribute["m_bIsPercentage"] else 1)
    if attribute.get("m_bInvertSign"):
        shown = -shown
    return f"{shown:+.{attribute['m_NumDecimals']}f}{'%' if attribute['m_bIsPercentage'] else ''}"


def _keystone_effects(root: Path, entry: dict[str, Any]) -> list[str]:
    asset = _asset_name(entry["m_Keystone"])
    props = _read(root / "Keystones" / f"{asset}.json")
    gui = _read(root / "GUI" / f"{_asset_name(props['m_GUIData'])}.json")
    attributes = gui.get("m_Attributes") or []
    effects: list[str] = []
    if "Modifiers" in props:
        effects = [
            f"{_number(mod['Value'], attr)} {_label(attr)}"
            for mod, attr in zip(props["Modifiers"], attributes, strict=False)
        ]
    elif "m_PointsToAdd" in props:
        effects = [f"+{props['m_PointsToAdd']} Skill Points"]
    else:
        effects = [_label(attr) for attr in attributes]
    # Some GUI assets are empty exports; fall back to the readable keystone ID.
    perk_id = re.sub(r"\d+$", "", entry["m_UniqueIdentifier"].split("Keystone_")[-1])
    return effects or [re.sub(r"(?<=[a-z])(?=[A-Z])", " ", perk_id)]


def specialization_catalog_from_fmodel(root_directory: Path | str) -> list[dict[str, Any]]:
    """Read Systems/Specialization (DA_*Track, Keystones, GUI, CF_* curves) into plain data."""
    root = Path(root_directory)
    tracks = []
    for track_file in sorted(root.glob("DA_*Track.json")):
        props = _read(track_file)
        ui = _read(root / "GUI" / f"{_asset_name(props['m_GUIData'])}.json")
        passives = []
        for passive, attr in zip(props["m_PassiveAttributes"], ui["m_Attributes"], strict=False):
            curve = _read(root / f"{_asset_name(passive['ValuePerLevel'])}.json")
            keys = curve["FloatCurve"]["Keys"]
            passives.append(
                {
                    "name": _label(attr),
                    "percentage": bool(attr["m_bIsPercentage"]),
                    "decimals": int(attr["m_NumDecimals"]),
                    "points": [[k["Time"], k["Value"]] for k in keys],
                }
            )
        perks = [
            {
                "id": k["m_UniqueIdentifier"],
                "level": k["m_Level"],
                "cost": k["m_Cost"],
                "effects": _keystone_effects(root, k),
            }
            for k in props["m_Keystones"]
        ]
        tracks.append(
            {
                "name": props["m_Type"].split("::")[-1],
                "xp_curve": props["m_XPCurve"],
                "passives": passives,
                "perks": perks,
            }
        )
    return tracks


def write_specialization_catalog(tracks: list[dict[str, Any]], destination: Path | str) -> None:
    payload = {"format_version": SPECIALIZATION_CATALOG_FORMAT_VERSION, "tracks": tracks}
    Path(destination).write_text(json.dumps(payload, indent=1), encoding="utf-8")


def load_specialization_catalog(path: Path | str | None = None) -> dict[str, Track]:
    default = files("dune_save_editor.data") / "specialization_catalog.json"
    payload = json.loads(Path(path or str(default)).read_text(encoding="utf-8"))
    if payload.get("format_version") != SPECIALIZATION_CATALOG_FORMAT_VERSION:
        raise ValueError("Unsupported specialization catalog format")
    return {
        t["name"]: Track(
            t["name"],
            tuple(t["xp_curve"]),
            tuple(
                Passive(p["name"], p["percentage"], p["decimals"], tuple(map(tuple, p["points"])))
                for p in t["passives"]
            ),
            tuple(Perk(p["id"], p["level"], p["cost"], tuple(p["effects"])) for p in t["perks"]),
        )
        for t in payload["tracks"]
    }


_EFFECT = re.compile(r"^(?P<sign>[+-])(?P<value>\d+(?:\.\d+)?)(?P<unit>%?) (?P<label>.+)$")


def total_bonuses(perks: list[Perk]) -> list[str]:
    """Sum numeric perk effects such as '+5% Headshot Damage' by label."""
    totals: dict[tuple[str, str], float] = {}
    other: list[str] = []
    for perk in perks:
        for effect in perk.effects:
            match = _EFFECT.match(effect)
            if not match:
                other.append(effect)
                continue
            amount = float(match["value"]) * (1 if match["sign"] == "+" else -1)
            key = (match["label"], match["unit"])
            totals[key] = totals.get(key, 0.0) + amount
    lines = [f"{v:+g}{unit} {label}" for (label, unit), v in sorted(totals.items())]
    counts = {text: other.count(text) for text in dict.fromkeys(other)}
    return lines + [f"{text} x{n}" if n > 1 else text for text, n in counts.items()]
