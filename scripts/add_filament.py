#!/usr/bin/env python3
"""Create a Bambu Studio user filament preset (.json + .info) on macOS, Windows, or Linux.

Reads the active user ID, Bambu Studio version, and configured printer from
BambuStudio.conf without modifying it, resolves the matching system parent
preset and base_id, and writes both the preset JSON and cloud-sync .info file.

With --out it only writes files to import, and needs no Bambu Studio on the computer.

Includes catalogs for 15 popular filament brands plus generic defaults.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from brands_data import (
    BRAND_ALIASES,
    BRAND_DISPLAY_NAMES,
    CHECKED,
    EXTRA_BRAND_COLORS,
    TIER12_CATALOGS,
    TIER12_MATERIAL_ALIASES,
)

REFERENCES = Path(__file__).resolve().parent.parent / "references"


def detect_bambu_dir(explicit_dir: str = "") -> Path:
    """Locate the Bambu Studio config directory on macOS, Windows, or Linux."""
    override = explicit_dir.strip() or os.environ.get("BAMBU_STUDIO_DIR", "").strip()
    if override:
        return Path(override).expanduser()

    home = Path.home()
    if sys.platform == "darwin":
        return home / "Library" / "Application Support" / "BambuStudio"
    if sys.platform == "win32":
        appdata = os.environ.get("APPDATA", "").strip()
        if appdata:
            return Path(appdata) / "BambuStudio"
        return home / "AppData" / "Roaming" / "BambuStudio"

    # Linux / BSD: check XDG_CONFIG_HOME, ~/.config, then Flatpak
    candidates: list[Path] = []
    xdg = os.environ.get("XDG_CONFIG_HOME", "").strip()
    if xdg:
        candidates.append(Path(xdg).expanduser() / "BambuStudio")
    candidates.append(home / ".config" / "BambuStudio")
    candidates.append(
        home / ".var" / "app" / "com.bambulab.BambuStudio" / "config" / "BambuStudio"
    )
    for cand in candidates:
        if cand.exists():
            return cand
    return candidates[0]


def sanitize_filename(name: str) -> str:
    """Replace characters disallowed in filenames on Windows/macOS/Linux."""
    return re.sub(r'[<>:"/\\|?*]+', "-", name).strip()

MATERIAL_DEFAULTS: dict[str, dict[str, object]] = {
    "silk pla": {
        "display": "Silk PLA",
        "parent_prefix": "Generic PLA Silk",
        "nozzle_temp": 220,
        "nozzle_low": 200,
        "nozzle_high": 230,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 10,
        "density": 1.25,
        "vitrification": 54,
        "cost": 22.99,
        "notes": "Set outer wall speed to 40-60 mm/s for maximum silk gloss.",
    },
    "pla": {
        "display": "PLA",
        "parent_prefix": "Generic PLA",
        "nozzle_temp": 215,
        "nozzle_low": 190,
        "nozzle_high": 230,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 15,
        "density": 1.24,
        "vitrification": 55,
        "cost": 19.99,
    },
    "pla+": {
        "display": "PLA+",
        "parent_prefix": "Generic PLA",
        "nozzle_temp": 220,
        "nozzle_low": 200,
        "nozzle_high": 235,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 16,
        "density": 1.24,
        "vitrification": 55,
        "cost": 21.99,
    },
    "matte pla": {
        "display": "Matte PLA",
        "parent_prefix": "Generic PLA",
        "nozzle_temp": 215,
        "nozzle_low": 190,
        "nozzle_high": 230,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 14,
        "density": 1.30,
        "vitrification": 55,
        "cost": 21.99,
    },
    "high speed pla": {
        "display": "High Speed PLA",
        "parent_prefix": "Generic PLA High Speed",
        "nozzle_temp": 220,
        "nozzle_low": 190,
        "nozzle_high": 240,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 21,
        "density": 1.24,
        "vitrification": 55,
        "cost": 21.99,
    },
    "pla-cf": {
        "display": "PLA-CF",
        "parent_prefix": "Generic PLA-CF",
        "nozzle_temp": 225,
        "nozzle_low": 210,
        "nozzle_high": 245,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 12,
        "density": 1.29,
        "vitrification": 55,
        "cost": 29.99,
        "notes": "Abrasive: hardened steel nozzle (>=0.4 mm) required.",
    },
    "petg": {
        "display": "PETG",
        "parent_prefix": "Generic PETG",
        "nozzle_temp": 245,
        "nozzle_low": 225,
        "nozzle_high": 260,
        "bed_temp": 70,
        "flow_ratio": 0.95,
        "mvs": 12,
        "density": 1.27,
        "vitrification": 70,
        "cost": 21.99,
    },
    "petg hf": {
        "display": "PETG HF",
        "parent_prefix": "Generic PETG HF",
        "nozzle_temp": 250,
        "nozzle_low": 230,
        "nozzle_high": 265,
        "bed_temp": 70,
        "flow_ratio": 0.95,
        "mvs": 18,
        "density": 1.27,
        "vitrification": 70,
        "cost": 22.99,
    },
    "petg-cf": {
        "display": "PETG-CF",
        "parent_prefix": "Generic PETG-CF",
        "nozzle_temp": 250,
        "nozzle_low": 240,
        "nozzle_high": 260,
        "bed_temp": 75,
        "flow_ratio": 0.95,
        "mvs": 10,
        "density": 1.29,
        "vitrification": 72,
        "cost": 29.99,
        "notes": "Abrasive: hardened steel nozzle (>=0.4 mm) required.",
    },
    "abs": {
        "display": "ABS",
        "parent_prefix": "Generic ABS",
        "nozzle_temp": 260,
        "nozzle_low": 245,
        "nozzle_high": 275,
        "bed_temp": 95,
        "flow_ratio": 0.95,
        "mvs": 15,
        "density": 1.05,
        "vitrification": 90,
        "cost": 22.99,
        "notes": "Enclosure and ventilation required.",
    },
    "asa": {
        "display": "ASA",
        "parent_prefix": "Generic ASA",
        "nozzle_temp": 260,
        "nozzle_low": 240,
        "nozzle_high": 270,
        "bed_temp": 95,
        "flow_ratio": 0.95,
        "mvs": 15,
        "density": 1.07,
        "vitrification": 90,
        "cost": 26.99,
        "notes": "Enclosure and ventilation recommended.",
    },
    "pc": {
        "display": "PC",
        "parent_prefix": "Generic PC",
        "nozzle_temp": 275,
        "nozzle_low": 260,
        "nozzle_high": 290,
        "bed_temp": 100,
        "flow_ratio": 0.95,
        "mvs": 14,
        "density": 1.20,
        "vitrification": 110,
        "cost": 32.99,
        "notes": "Enclosure, dry filament, and bed glue stick required.",
    },
    "pa": {
        "display": "PA",
        "parent_prefix": "Generic PA",
        "nozzle_temp": 265,
        "nozzle_low": 250,
        "nozzle_high": 280,
        "bed_temp": 80,
        "flow_ratio": 0.95,
        "mvs": 10,
        "density": 1.14,
        "vitrification": 70,
        "cost": 34.99,
        "notes": "Very hygroscopic: dry thoroughly before printing; enclosure required.",
    },
    "pa-cf": {
        "display": "PA-CF",
        "parent_prefix": "Generic PA-CF",
        "nozzle_temp": 275,
        "nozzle_low": 260,
        "nozzle_high": 290,
        "bed_temp": 85,
        "flow_ratio": 0.95,
        "mvs": 10,
        "density": 1.20,
        "vitrification": 85,
        "cost": 49.99,
        "notes": "Abrasive: hardened steel nozzle, enclosure, and dry box required; use external spool.",
    },
    "tpu": {
        "display": "TPU 95A",
        "parent_prefix": "Generic TPU",
        "nozzle_temp": 225,
        "nozzle_low": 200,
        "nozzle_high": 235,
        "bed_temp": 45,
        "flow_ratio": 0.98,
        "mvs": 3.5,
        "density": 1.21,
        "vitrification": 40,
        "cost": 29.99,
        "notes": "Use external spool holder (not standard AMS).",
    },
    "tpu for ams": {
        "display": "TPU for AMS",
        "parent_prefix": "Generic TPU for AMS",
        "nozzle_temp": 230,
        "nozzle_low": 220,
        "nozzle_high": 240,
        "bed_temp": 35,
        "flow_ratio": 0.98,
        "mvs": 5,
        "density": 1.21,
        "vitrification": 45,
        "cost": 34.99,
    },
    "pva": {
        "display": "PVA",
        "parent_prefix": "Generic PVA",
        "nozzle_temp": 205,
        "nozzle_low": 190,
        "nozzle_high": 220,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 6,
        "density": 1.23,
        "vitrification": 45,
        "cost": 39.99,
        "notes": "Water-soluble support; extremely moisture-sensitive.",
    },
    "hips": {
        "display": "HIPS",
        "parent_prefix": "Generic HIPS",
        "nozzle_temp": 240,
        "nozzle_low": 225,
        "nozzle_high": 255,
        "bed_temp": 95,
        "flow_ratio": 0.95,
        "mvs": 12,
        "density": 1.04,
        "vitrification": 85,
        "cost": 24.99,
        "notes": "Dissolvable ABS support (D-Limonene); enclosure recommended.",
    },
}

# Complete SUNLU filament catalog, grounded in Bambu Studio's built-in
# system/BBL/filament/SUNLU/* @base.json profiles and SUNLU official specs.
SUNLU_CATALOG: dict[str, dict[str, object]] = {
    # --- Standard & High-Speed PLA ---
    "pla": {
        "display": "PLA",
        "parent_prefix": "Generic PLA",
        "nozzle_temp": 215,
        "nozzle_low": 190,
        "nozzle_high": 230,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 15,
        "density": 1.24,
        "vitrification": 55,
        "cost": 17.99,
    },
    "pla+": {
        "display": "PLA+",
        "parent_prefix": "Generic PLA",
        "nozzle_temp": 220,
        "nozzle_low": 200,
        "nozzle_high": 235,
        "bed_temp": 55,
        "flow_ratio": 1.0,
        "mvs": 12,
        "density": 1.23,
        "vitrification": 54,
        "cost": 18.99,
    },
    "pla+ 2.0": {
        "display": "PLA+ 2.0",
        "parent_prefix": "Generic PLA High Speed",
        "nozzle_temp": 220,
        "nozzle_low": 205,
        "nozzle_high": 245,
        "bed_temp": 55,
        "flow_ratio": 1.0,
        "mvs": 22,
        "density": 1.21,
        "vitrification": 54,
        "cost": 18.99,
    },
    "pla meta": {
        "display": "PLA Meta",
        "parent_prefix": "Generic PLA",
        "nozzle_temp": 195,
        "nozzle_low": 185,
        "nozzle_high": 225,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 18,
        "density": 1.24,
        "vitrification": 50,
        "cost": 19.99,
        "notes": "Low-temperature high-flow PLA; bump temp to 210-220 C for very fast prints.",
    },
    "high speed pla": {
        "display": "High Speed PLA",
        "parent_prefix": "Generic PLA High Speed",
        "nozzle_temp": 225,
        "nozzle_low": 190,
        "nozzle_high": 260,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 24,
        "density": 1.24,
        "vitrification": 55,
        "cost": 19.99,
    },
    "pla matte": {
        "display": "PLA Matte",
        "parent_prefix": "Generic PLA",
        "nozzle_temp": 220,
        "nozzle_low": 205,
        "nozzle_high": 245,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 21,
        "density": 1.30,
        "vitrification": 54,
        "cost": 25.99,
    },
    # --- Aesthetic & Specialty PLA ---
    "silk pla": {
        "display": "Silk PLA",
        "parent_prefix": "Generic PLA Silk",
        "nozzle_temp": 220,
        "nozzle_low": 200,
        "nozzle_high": 230,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 10,
        "density": 1.25,
        "vitrification": 54,
        "cost": 22.99,
        "notes": "Set outer wall speed to 40-60 mm/s for maximum silk gloss; dry before printing.",
    },
    "silk pla+": {
        "display": "Silk PLA+",
        "parent_prefix": "Generic PLA Silk",
        "nozzle_temp": 230,
        "nozzle_low": 205,
        "nozzle_high": 235,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 16,
        "density": 1.25,
        "vitrification": 54,
        "cost": 29.99,
        "notes": "Matches Bambu SUNLU Silk PLA+ base; set outer wall speed to 40-60 mm/s (or lower MVS to 10-12) for peak shine.",
    },
    "rainbow pla": {
        "display": "Rainbow PLA",
        "parent_prefix": "Generic PLA",
        "nozzle_temp": 215,
        "nozzle_low": 195,
        "nozzle_high": 230,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 15,
        "density": 1.24,
        "vitrification": 55,
        "cost": 22.99,
    },
    "pla marble": {
        "display": "PLA Marble",
        "parent_prefix": "Generic PLA",
        "nozzle_temp": 220,
        "nozzle_low": 190,
        "nozzle_high": 260,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 15,
        "density": 1.25,
        "vitrification": 54,
        "cost": 31.99,
        "notes": "Prefer >=0.4 mm nozzle (avoid 0.2 mm to prevent clogs).",
    },
    "wood pla": {
        "display": "Wood PLA",
        "parent_prefix": "Generic PLA",
        "nozzle_temp": 215,
        "nozzle_low": 195,
        "nozzle_high": 260,
        "bed_temp": 55,
        "flow_ratio": 1.0,
        "mvs": 16,
        "density": 1.10,
        "vitrification": 54,
        "cost": 26.99,
        "notes": "Mildly abrasive: use >=0.4 mm hardened nozzle and dry before printing.",
    },
    "glow pla": {
        "display": "Glow PLA",
        "parent_prefix": "Generic PLA",
        "nozzle_temp": 220,
        "nozzle_low": 200,
        "nozzle_high": 240,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 14,
        "density": 1.26,
        "vitrification": 54,
        "cost": 24.99,
        "notes": "Abrasive: hardened steel nozzle required; watch PTFE wear if used in AMS.",
    },
    "sparkle pla": {
        "display": "Sparkle PLA",
        "parent_prefix": "Generic PLA",
        "nozzle_temp": 220,
        "nozzle_low": 200,
        "nozzle_high": 230,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 14,
        "density": 1.25,
        "vitrification": 54,
        "cost": 24.99,
        "notes": "Use >=0.4 mm nozzle (hardened recommended).",
    },
    "pla-cf": {
        "display": "PLA-CF",
        "parent_prefix": "Generic PLA-CF",
        "nozzle_temp": 230,
        "nozzle_low": 215,
        "nozzle_high": 245,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 12,
        "density": 1.29,
        "vitrification": 55,
        "cost": 29.99,
        "notes": "Abrasive: hardened steel nozzle required (>=0.4 mm, 0.6 mm ideal); dry at 50 C / 8 h.",
    },
    # --- PETG Family ---
    "petg": {
        "display": "PETG",
        "parent_prefix": "Generic PETG",
        "nozzle_temp": 245,
        "nozzle_low": 220,
        "nozzle_high": 260,
        "bed_temp": 70,
        "flow_ratio": 0.95,
        "mvs": 12,
        "density": 1.27,
        "vitrification": 70,
        "cost": 18.99,
        "notes": "Dry at 65 C / 6 h; use glue stick as release agent on smooth plates.",
    },
    "high speed petg": {
        "display": "High Speed PETG",
        "parent_prefix": "Generic PETG HF",
        "nozzle_temp": 250,
        "nozzle_low": 230,
        "nozzle_high": 265,
        "bed_temp": 70,
        "flow_ratio": 0.95,
        "mvs": 18,
        "density": 1.27,
        "vitrification": 70,
        "cost": 20.99,
    },
    "matte petg": {
        "display": "Matte PETG",
        "parent_prefix": "Generic PETG",
        "nozzle_temp": 245,
        "nozzle_low": 225,
        "nozzle_high": 255,
        "bed_temp": 70,
        "flow_ratio": 0.95,
        "mvs": 12,
        "density": 1.27,
        "vitrification": 70,
        "cost": 21.99,
    },
    "petg-cf": {
        "display": "PETG-CF",
        "parent_prefix": "Generic PETG-CF",
        "nozzle_temp": 250,
        "nozzle_low": 240,
        "nozzle_high": 260,
        "bed_temp": 75,
        "flow_ratio": 0.95,
        "mvs": 10,
        "density": 1.29,
        "vitrification": 72,
        "cost": 29.99,
        "notes": "Abrasive: hardened steel nozzle required; dry at 70 C / 6 h.",
    },
    # --- Engineering (ABS, ASA, PC, PA) ---
    "abs": {
        "display": "ABS",
        "parent_prefix": "Generic ABS",
        "nozzle_temp": 260,
        "nozzle_low": 245,
        "nozzle_high": 275,
        "bed_temp": 95,
        "flow_ratio": 0.95,
        "mvs": 15,
        "density": 1.05,
        "vitrification": 90,
        "cost": 19.99,
        "notes": "Enclosure and ventilation required.",
    },
    "easy abs": {
        "display": "Easy ABS",
        "parent_prefix": "Generic ABS",
        "nozzle_temp": 255,
        "nozzle_low": 240,
        "nozzle_high": 270,
        "bed_temp": 90,
        "flow_ratio": 0.95,
        "mvs": 15,
        "density": 1.06,
        "vitrification": 88,
        "cost": 21.99,
        "notes": "Lower-warp ABS; enclosure and ventilation still recommended.",
    },
    "high speed abs": {
        "display": "High Speed ABS",
        "parent_prefix": "Generic ABS",
        "nozzle_temp": 265,
        "nozzle_low": 250,
        "nozzle_high": 280,
        "bed_temp": 95,
        "flow_ratio": 0.95,
        "mvs": 20,
        "density": 1.05,
        "vitrification": 90,
        "cost": 21.99,
        "notes": "Enclosure and ventilation required.",
    },
    "asa": {
        "display": "ASA",
        "parent_prefix": "Generic ASA",
        "nozzle_temp": 260,
        "nozzle_low": 240,
        "nozzle_high": 270,
        "bed_temp": 95,
        "flow_ratio": 0.95,
        "mvs": 15,
        "density": 1.07,
        "vitrification": 90,
        "cost": 24.99,
        "notes": "UV-resistant outdoor filament; enclosure and ventilation required.",
    },
    "pc": {
        "display": "PC",
        "parent_prefix": "Generic PC",
        "nozzle_temp": 275,
        "nozzle_low": 260,
        "nozzle_high": 290,
        "bed_temp": 100,
        "flow_ratio": 0.95,
        "mvs": 14,
        "density": 1.20,
        "vitrification": 110,
        "cost": 29.99,
        "notes": "Enclosure, glue stick, and drying (80 C / 8 h) required.",
    },
    "pc-abs": {
        "display": "PC-ABS",
        "parent_prefix": "Generic PC",
        "nozzle_temp": 270,
        "nozzle_low": 255,
        "nozzle_high": 285,
        "bed_temp": 100,
        "flow_ratio": 0.95,
        "mvs": 14,
        "density": 1.13,
        "vitrification": 100,
        "cost": 29.99,
        "notes": "Enclosure and drying required.",
    },
    "easy pa": {
        "display": "Easy PA",
        "parent_prefix": "Generic PA",
        "nozzle_temp": 265,
        "nozzle_low": 250,
        "nozzle_high": 280,
        "bed_temp": 80,
        "flow_ratio": 0.95,
        "mvs": 10,
        "density": 1.14,
        "vitrification": 70,
        "cost": 34.99,
        "notes": "Very hygroscopic: dry at 80 C / 12 h and print from a dry box; enclosure required.",
    },
    "pa-cf": {
        "display": "PA-CF",
        "parent_prefix": "Generic PA-CF",
        "nozzle_temp": 275,
        "nozzle_low": 260,
        "nozzle_high": 290,
        "bed_temp": 85,
        "flow_ratio": 0.95,
        "mvs": 10,
        "density": 1.20,
        "vitrification": 85,
        "cost": 49.99,
        "notes": "Abrasive: hardened steel nozzle (0.4-0.6 mm), enclosure, dry at 80 C / 12 h; external spool recommended.",
    },
    "pa6-gf": {
        "display": "PA6-GF",
        "parent_prefix": "Generic PA-CF",
        "nozzle_temp": 275,
        "nozzle_low": 260,
        "nozzle_high": 290,
        "bed_temp": 85,
        "flow_ratio": 0.95,
        "mvs": 10,
        "density": 1.32,
        "vitrification": 85,
        "cost": 44.99,
        "notes": "Abrasive: hardened steel nozzle, enclosure, dry at 80 C / 12 h; external spool recommended.",
    },
    # --- Flexible (TPU) ---
    "tpu 95a": {
        "display": "TPU 95A",
        "parent_prefix": "Generic TPU",
        "nozzle_temp": 225,
        "nozzle_low": 200,
        "nozzle_high": 235,
        "bed_temp": 45,
        "flow_ratio": 0.98,
        "mvs": 3.5,
        "density": 1.21,
        "vitrification": 40,
        "cost": 25.99,
        "notes": "External spool only (do not feed soft TPU through standard AMS); dry at 60 C / 6 h.",
    },
    "tpu 90a": {
        "display": "TPU 90A",
        "parent_prefix": "Generic TPU",
        "nozzle_temp": 230,
        "nozzle_low": 215,
        "nozzle_high": 240,
        "bed_temp": 45,
        "flow_ratio": 0.98,
        "mvs": 2.5,
        "density": 1.20,
        "vitrification": 40,
        "cost": 27.99,
        "notes": "Soft TPU: external spool only, print <=40 mm/s with minimal retraction.",
    },
    "silk tpu": {
        "display": "Silk TPU",
        "parent_prefix": "Generic TPU",
        "nozzle_temp": 225,
        "nozzle_low": 205,
        "nozzle_high": 235,
        "bed_temp": 45,
        "flow_ratio": 0.98,
        "mvs": 3.5,
        "density": 1.21,
        "vitrification": 40,
        "cost": 27.99,
        "notes": "External spool only; slow outer walls for glossy finish.",
    },
    "high speed tpu": {
        "display": "High Speed TPU",
        "parent_prefix": "Generic TPU",
        "nozzle_temp": 230,
        "nozzle_low": 210,
        "nozzle_high": 240,
        "bed_temp": 45,
        "flow_ratio": 0.98,
        "mvs": 6.0,
        "density": 1.21,
        "vitrification": 40,
        "cost": 27.99,
        "notes": "External spool only.",
    },
    # --- Support ---
    "pva": {
        "display": "PVA",
        "parent_prefix": "Generic PVA",
        "nozzle_temp": 205,
        "nozzle_low": 190,
        "nozzle_high": 220,
        "bed_temp": 55,
        "flow_ratio": 0.98,
        "mvs": 6.0,
        "density": 1.23,
        "vitrification": 45,
        "cost": 39.99,
        "notes": "Water-soluble support; keep bone dry.",
    },
    "hips": {
        "display": "HIPS",
        "parent_prefix": "Generic HIPS",
        "nozzle_temp": 240,
        "nozzle_low": 225,
        "nozzle_high": 255,
        "bed_temp": 95,
        "flow_ratio": 0.95,
        "mvs": 12,
        "density": 1.04,
        "vitrification": 85,
        "cost": 24.99,
        "notes": "Dissolvable ABS support (D-Limonene); enclosure recommended.",
    },
}

SUNLU_ALIASES: dict[str, str] = {
    "standard pla": "pla",
    "basic pla": "pla",
    "pla plus": "pla+",
    "pla pro": "pla+",
    "pla plus 2.0": "pla+ 2.0",
    "pla 2.0": "pla+ 2.0",
    "pla2.0": "pla+ 2.0",
    "pla+2.0": "pla+ 2.0",
    "meta pla": "pla meta",
    "pla-meta": "pla meta",
    "hs pla": "high speed pla",
    "rapid pla": "high speed pla",
    "matte pla": "pla matte",
    "shiny silk pla": "silk pla",
    "pla silk": "silk pla",
    "silk pla plus": "silk pla+",
    "pla silk+": "silk pla+",
    "dual color silk pla": "silk pla+",
    "dual-color silk pla": "silk pla+",
    "tri-color silk pla": "silk pla+",
    "tri color silk pla": "silk pla+",
    "rainbow silk pla": "silk pla+",
    "silk rainbow pla": "silk pla+",
    "multicolor pla": "rainbow pla",
    "gradient pla": "rainbow pla",
    "marble pla": "pla marble",
    "pla wood": "wood pla",
    "glow in the dark pla": "glow pla",
    "luminous pla": "glow pla",
    "pla glow": "glow pla",
    "twinkling pla": "sparkle pla",
    "glitter pla": "sparkle pla",
    "pla sparkle": "sparkle pla",
    "pla carbon fiber": "pla-cf",
    "pla-cf15": "pla-cf",
    "petg 2.0": "petg",
    "translucent petg": "petg",
    "hs petg": "high speed petg",
    "rapid petg": "high speed petg",
    "petg hf": "high speed petg",
    "petg matte": "matte petg",
    "petg carbon fiber": "petg-cf",
    "petg-cf10": "petg-cf",
    "abs 2.0": "abs",
    "hs abs": "high speed abs",
    "polycarbonate": "pc",
    "pc/abs": "pc-abs",
    "pa": "easy pa",
    "nylon": "easy pa",
    "pa6": "easy pa",
    "pa12": "easy pa",
    "pa12-cf": "pa-cf",
    "pa12-cf20": "pa-cf",
    "pa6-cf": "pa-cf",
    "nylon cf": "pa-cf",
    "nylon carbon fiber": "pa-cf",
    "pa6-gf25": "pa6-gf",
    "pa-gf": "pa6-gf",
    "tpu": "tpu 95a",
    "tpu silk": "silk tpu",
    "hs tpu": "high speed tpu",
}

SUNLU_COLORS: dict[str, tuple[str, str]] = {
    # --- Silk PLA / Silk PLA+ ---
    "silk white": ("Silk White", "#FFFFF9"),
    "silk black": ("Silk Black", "#1D1C1B"),
    "silk grey": ("Silk Grey", "#7F95A5"),
    "silk silver": ("Silk Silver", "#C0C0C0"),
    "silk gold": ("Silk Gold", "#D4AF37"),
    "silk light gold": ("Silk Light Gold", "#F1BE48"),
    "silk copper": ("Silk Copper", "#B87333"),
    "silk bronze": ("Silk Bronze", "#8C5A2B"),
    "silk rose gold": ("Silk Rose Gold", "#D99B9B"),
    "silk pink": ("Silk Pink", "#F95D73"),
    "silk hot pink": ("Silk Hot Pink", "#E91E8C"),
    "silk red": ("Silk Red", "#C81D25"),
    "silk candy red": ("Silk Candy Red", "#E03C31"),
    "silk orange": ("Silk Orange", "#F26B1D"),
    "silk yellow": ("Silk Yellow", "#F4D03F"),
    "silk green": ("Silk Green", "#2EA043"),
    "silk mint green": ("Silk Mint Green", "#7FD8BE"),
    "silk lime green": ("Silk Lime Green", "#84CC16"),
    "silk blue": ("Silk Blue", "#1F6FEB"),
    "silk sky blue": ("Silk Sky Blue", "#4EA8DE"),
    "silk cyan": ("Silk Cyan", "#29B6D8"),
    "silk purple": ("Silk Purple", "#7B3FE4"),
    "silk lavender": ("Silk Lavender", "#B39DDB"),
    # --- Dual-Color, Tri-Color & Rainbow ---
    "silk dual black-red": ("Silk Dual Black-Red", "#9E1B24"),
    "silk dual black-blue": ("Silk Dual Black-Blue", "#0C4873"),
    "silk dual black-green": ("Silk Dual Black-Green", "#1E6B3A"),
    "silk dual black-gold": ("Silk Dual Black-Gold", "#8F7326"),
    "silk dual black-purple": ("Silk Dual Black-Purple", "#522B96"),
    "silk dual gold-silver": ("Silk Dual Gold-Silver", "#D4C485"),
    "silk dual red-gold": ("Silk Dual Red-Gold", "#D45526"),
    "silk dual red-blue": ("Silk Dual Red-Blue", "#6F3B8E"),
    "silk dual blue-green": ("Silk Dual Blue-Green", "#1C8A7A"),
    "silk tri-color red-yellow-blue": ("Silk Tri-Color Red-Yellow-Blue", "#D96B43"),
    "silk tri-color red-green-blue": ("Silk Tri-Color Red-Green-Blue", "#4F6D7A"),
    "silk tri-color gold-silver-copper": ("Silk Tri-Color Gold-Silver-Copper", "#C99A5B"),
    "silk rainbow": ("Silk Rainbow", "#FF3A2F"),
    "rainbow": ("Rainbow", "#FF6B4A"),
    # --- Standard PLA / PLA+ / PETG / ABS / ASA / TPU ---
    "black": ("Black", "#000000"),
    "white": ("White", "#FFFFFF"),
    "warm white": ("Warm White", "#F5F0E6"),
    "grey": ("Grey", "#75787B"),
    "dark grey": ("Dark Grey", "#4A4D50"),
    "light grey": ("Light Grey", "#B8BCC0"),
    "silver": ("Silver", "#A6ABB0"),
    "red": ("Red", "#D32F2F"),
    "dark red": ("Dark Red", "#8B1E24"),
    "orange": ("Orange", "#F57C00"),
    "sunny orange": ("Sunny Orange", "#FF7A1A"),
    "yellow": ("Yellow", "#FBC02D"),
    "green": ("Green", "#2E7D32"),
    "grass green": ("Grass Green", "#52A447"),
    "olive green": ("Olive Green", "#5A6D3D"),
    "mint green": ("Mint Green", "#86D9B8"),
    "lime green": ("Lime Green", "#8BC34A"),
    "teal": ("Teal", "#00897B"),
    "cyan": ("Cyan", "#00ACC1"),
    "sky blue": ("Sky Blue", "#4FC3F7"),
    "blue": ("Blue", "#1565C0"),
    "navy blue": ("Navy Blue", "#1B365D"),
    "purple": ("Purple", "#6A1B9A"),
    "pink": ("Pink", "#F48FB1"),
    "hot pink": ("Hot Pink", "#E91E63"),
    "brown": ("Brown", "#6D4C41"),
    "coffee": ("Coffee", "#5C4033"),
    "beige": ("Beige", "#D8C7A8"),
    "tan": ("Tan", "#C6A67D"),
    "skin": ("Skin", "#E8BE9E"),
    "gold": ("Gold", "#C9A227"),
    "bronze": ("Bronze", "#8D6239"),
    "transparent": ("Transparent", "#EAEFF2"),
    # --- Matte & Meta Signature Colors ---
    "matte black": ("Matte Black", "#1F2123"),
    "matte white": ("Matte White", "#F4F4F2"),
    "matte grey": ("Matte Grey", "#808088"),
    "matte clay": ("Matte Clay", "#858585"),
    "matte olive green": ("Matte Olive Green", "#5A6D3D"),
    "matte grass green": ("Matte Grass Green", "#6AA85B"),
    "matte mint": ("Matte Mint", "#9ADBC5"),
    "matte blue": ("Matte Blue", "#2B6CB0"),
    "meta blue": ("Meta Blue", "#00AECC"),
    "matte navy blue": ("Matte Navy Blue", "#263B59"),
    "sakura pink": ("Sakura Pink", "#F5B2C1"),
    "taro purple": ("Taro Purple", "#A299D0"),
    "matte red": ("Matte Red", "#C23B3B"),
    "matte terracotta": ("Matte Terracotta", "#B85D43"),
    "matte sunny orange": ("Matte Sunny Orange", "#EB7A34"),
    "matte lemon yellow": ("Matte Lemon Yellow", "#E8D05B"),
    "matte sand": ("Matte Sand", "#D4C3A3"),
    "matte peach": ("Matte Peach", "#F2B8A0"),
    # --- Specialty Finishes ---
    "marble white": ("Marble White", "#E8E6E1"),
    "marble grey": ("Marble Grey", "#B8B8B4"),
    "wood": ("Wood", "#C8A27A"),
    "dark wood": ("Dark Wood", "#6F4E37"),
    "glow green": ("Glow Green", "#98FF98"),
    "glow blue": ("Glow Blue", "#66D9FF"),
    "glow white": ("Glow White", "#F2F7E8"),
    "sparkle black": ("Sparkle Black", "#2B2B30"),
    "sparkle blue": ("Sparkle Blue", "#234B8A"),
    "sparkle purple": ("Sparkle Purple", "#5B3A82"),
    "carbon fiber black": ("Carbon Fiber Black", "#1E1E20"),
}

SUNLU_COLOR_ALIASES: dict[str, str] = {
    "gray": "grey",
    "dark gray": "dark grey",
    "charcoal": "dark grey",
    "light gray": "light grey",
    "silk gray": "silk grey",
    "matte gray": "matte grey",
    "clay": "matte clay",
    "clay grey": "matte clay",
    "marble gray": "marble grey",
    "marble": "marble white",
    "white marble": "marble white",
    "pure white": "white",
    "cold white": "white",
    "ivory": "warm white",
    "ivory white": "warm white",
    "bone white": "warm white",
    "jet black": "black",
    "meta black": "matte black",
    "meta white": "matte white",
    "matte pink": "sakura pink",
    "meta sakura pink": "sakura pink",
    "matte lavender": "taro purple",
    "meta taro purple": "taro purple",
    "matte sky blue": "meta blue",
    "meta cyan": "meta blue",
    "matte orange": "matte sunny orange",
    "matte yellow": "matte lemon yellow",
    "matte beige": "matte sand",
    "matte green": "matte grass green",
    "matte mint green": "matte mint",
    "matte dark blue": "matte navy blue",
    "matte army green": "matte olive green",
    "army green": "olive green",
    "mint": "mint green",
    "silk mint": "silk mint green",
    "silk turquoise": "silk cyan",
    "silk teal": "silk cyan",
    "silk fuchsia": "silk hot pink",
    "silk magenta": "silk hot pink",
    "silk violet": "silk purple",
    "fuchsia": "hot pink",
    "magenta": "hot pink",
    "violet": "purple",
    "light blue": "sky blue",
    "dark blue": "navy blue",
    "royal blue": "blue",
    "aqua": "cyan",
    "turquoise": "cyan",
    "burgundy": "dark red",
    "wine red": "dark red",
    "cherry red": "red",
    "tangerine": "sunny orange",
    "lemon yellow": "yellow",
    "cream": "beige",
    "sand": "beige",
    "khaki": "tan",
    "peach": "skin",
    "clear": "transparent",
    "natural": "transparent",
    "light gold": "silk light gold",
    "champagne gold": "silk light gold",
    "rose gold": "silk rose gold",
    "copper": "silk copper",
    "light wood": "wood",
    "oak": "wood",
    "pine": "wood",
    "walnut": "dark wood",
    "luminous green": "glow green",
    "glow in the dark": "glow green",
    "luminous blue": "glow blue",
    "luminous white": "glow white",
    "twinkling black": "sparkle black",
    "galaxy black": "sparkle black",
    "twinkling blue": "sparkle blue",
    "twinkling purple": "sparkle purple",
    "cf black": "carbon fiber black",
    "dual black blue": "silk dual black-blue",
    "dual black red": "silk dual black-red",
    "dual black green": "silk dual black-green",
    "dual black gold": "silk dual black-gold",
    "dual black purple": "silk dual black-purple",
    "dual gold silver": "silk dual gold-silver",
    "dual red gold": "silk dual red-gold",
    "dual red blue": "silk dual red-blue",
    "dual blue green": "silk dual blue-green",
    "rainbow silk": "silk rainbow",
}


ALL_COLORS: dict[str, tuple[str, str]] = {**SUNLU_COLORS, **EXTRA_BRAND_COLORS}


def canonical_brand_key(vendor: str) -> str:
    key = " ".join(vendor.strip().lower().split())
    return BRAND_ALIASES.get(key, key)


def get_brand_catalog(brand_key: str) -> tuple[dict[str, dict[str, object]] | None, dict[str, str]]:
    if brand_key in ("sunlu", "jayo"):
        return SUNLU_CATALOG, SUNLU_ALIASES
    if brand_key in TIER12_CATALOGS:
        return TIER12_CATALOGS[brand_key], TIER12_MATERIAL_ALIASES.get(brand_key, {})
    return None, {}


def resolve_color_hex(color: str, material: str, explicit_hex: str) -> str | None:
    if explicit_hex.strip():
        hx = explicit_hex.strip().upper()
        return hx if hx.startswith("#") else f"#{hx}"
    if not color.strip():
        return None
    key = " ".join(color.strip().lower().split())
    mat_low = material.strip().lower()
    candidates = [key]
    if "silk" in mat_low and not key.startswith("silk "):
        candidates.insert(0, f"silk {key}")
    elif "matte" in mat_low and not key.startswith("matte "):
        candidates.insert(0, f"matte {key}")
    elif "glow" in mat_low and not key.startswith("glow "):
        candidates.insert(0, f"glow {key}")
    elif "sparkle" in mat_low and not key.startswith("sparkle "):
        candidates.insert(0, f"sparkle {key}")
    elif "marble" in mat_low and not key.startswith("marble "):
        candidates.insert(0, f"marble {key}")

    for cand in candidates:
        canonical = SUNLU_COLOR_ALIASES.get(cand, cand)
        if canonical in ALL_COLORS:
            return ALL_COLORS[canonical][1]
    return None


def resolve_material_spec(vendor: str, material: str, base_material: str = "") -> dict[str, object]:
    """Return tuned settings. An unknown material is an error, never a silent PLA.

    'origin' says where the numbers come from: 'checked' (the maker), 'list' (a starting guess) or 'generic'.
    """
    key = " ".join(material.strip().lower().split())
    brand_key = canonical_brand_key(vendor)
    catalog, aliases = get_brand_catalog(brand_key)
    if catalog is not None:
        canonical = aliases.get(key, key)
        if canonical in catalog:
            checked = CHECKED.get((brand_key, canonical))
            return {**catalog[canonical], **(checked or {}), "origin": "checked" if checked else "list"}
    if key in MATERIAL_DEFAULTS:
        return {**MATERIAL_DEFAULTS[key], "origin": "generic"}
    base = " ".join(base_material.strip().lower().split())
    if base in MATERIAL_DEFAULTS:
        return {**MATERIAL_DEFAULTS[base], "display": material.strip(), "origin": "generic"}
    known = ", ".join(str(s["display"]) for s in MATERIAL_DEFAULTS.values())
    raise ValueError(
        f"Unknown material '{base_material.strip() or material.strip()}'. Check the spool and pass "
        f"--base-material with one of: {known}"
    )


def load_studio_context(bambu_dir: Path) -> tuple[str, str, str]:
    conf_path = bambu_dir / "BambuStudio.conf"
    if not conf_path.exists():
        raise FileNotFoundError(f"BambuStudio.conf not found at {conf_path}")
    # On Windows, Bambu Studio appends a "# MD5 checksum ..." line after the JSON.
    text = conf_path.read_text(encoding="utf-8-sig").lstrip()
    conf, _ = json.JSONDecoder().raw_decode(text)
    app = conf.get("app", {})
    presets = conf.get("presets", {})
    user_id = str(app.get("preset_folder") or "default")
    version = str(app.get("version") or "02.09.02.65")
    machine = str(presets.get("machine") or "")
    return user_id, version, machine


def short_printer_suffix(machine: str) -> str:
    """Convert 'Bambu Lab X2D 0.4 nozzle' -> 'BBL X2D 0.4 nozzle'."""
    if machine.startswith("Bambu Lab "):
        return "BBL " + machine[len("Bambu Lab ") :]
    return machine


def load_local_presets(bambu_dir: Path) -> dict[str, dict]:
    """Bambu's filament presets from this computer's Bambu Studio: {name: {temp, low, high, flow, bed, density, id, machines}}."""
    raw: dict[str, dict] = {}
    for path in (bambu_dir / "system" / "BBL" / "filament").rglob("*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        raw[str(data.get("name", path.stem))] = data

    def value(name: str, field: str, seen: tuple[str, ...] = ()) -> object:
        """A preset's own value, then its 'include' files, then its parent."""
        data = raw.get(name)
        if data is None or name in seen:
            return None
        if field in data:
            return data[field]
        for other in [*reversed(data.get("include") or []), data.get("inherits")]:
            found = value(other, field, (*seen, name)) if other else None
            if found is not None:
                return found
        return None

    def number(name: str, field: str) -> float | None:
        """The lowest value, when a preset lists one for each kind of nozzle."""
        found = value(name, field)
        found = found if isinstance(found, list) else [found]
        numbers = [float(v) for v in found if v not in (None, "", "nil")]
        return min(numbers) if numbers else None

    out: dict[str, dict] = {}
    for name, data in raw.items():
        machines = data.get("compatible_printers")
        if data.get("instantiation") == "false" or not machines:
            continue
        row = {field: number(name, key) for field, key in PRESET_FIELDS.items()}
        if row["flow"] is not None:
            out[name] = {**row, "id": str(data.get("setting_id", "")), "machines": set(machines)}
    return out


PRESET_FIELDS = {
    "temp": "nozzle_temperature",
    "low": "nozzle_temperature_range_low",
    "high": "nozzle_temperature_range_high",
    "flow": "filament_max_volumetric_speed",
    "bed": "textured_plate_temp",
    "density": "filament_density",
}


def load_bundled_presets() -> tuple[dict[str, dict], str]:
    """The same table from references/bambu-presets.json, for a computer without Bambu Studio."""
    data = json.loads((REFERENCES / "bambu-presets.json").read_text(encoding="utf-8"))
    out = {name: {**row, "id": "", "machines": set()} for name, row in data["presets"].items()}
    for machine, names in data["machines"].items():
        for name in names:
            out[name]["machines"].add(machine)
    return out, data["version"]


def machine_name(text: str, nozzle: str, presets: dict[str, dict]) -> str:
    """'H3C' -> 'Bambu Lab H3C 0.4 nozzle'. Unknown printers are an error."""
    known = {m.lower(): m for row in presets.values() for m in row["machines"]}
    short = text.strip()
    if re.match(r"bambu lab ", short, re.I):
        short = short[len("Bambu Lab ") :]
    short = re.sub(r"^X1C\b", "X1 Carbon", short, flags=re.I)
    full = f"bambu lab {short}" if short.lower().endswith("nozzle") else f"bambu lab {short} {nozzle} nozzle"
    if full.lower() in known:
        return known[full.lower()]
    models = sorted({re.sub(r"^Bambu Lab | [\d.]+ nozzle$", "", m) for m in known.values()})
    raise ValueError(f"No Bambu presets for '{text}' with that nozzle. Known printers: {', '.join(models)}")


def brand_preset(presets: dict[str, dict], names: list[str], machine: str | None) -> str | None:
    """Bambu's own preset for this brand and material. With machine None: for any printer, but not for a 0.2 mm nozzle."""
    wanted = {n.lower() for n in names}
    for name in sorted(presets):
        if name.split(" @")[0].lower() in wanted:
            if (machine in presets[name]["machines"]) if machine else any("0.2 nozzle" not in m for m in presets[name]["machines"]):
                return name
    return None


def parse_label(text: str) -> tuple[int, int]:
    m = re.fullmatch(r"\s*(\d{3})\s*(?:-|\u2013|to)\s*(\d{3})\s*(?:\u00b0?\s*C)?\s*", text, re.I)
    if not m or int(m[1]) > int(m[2]):
        raise ValueError(f"'{text}' is not a temperature range. Use Celsius from the spool, e.g. --label 200-230")
    return int(m[1]), int(m[2])


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Add a Bambu Studio user filament preset.")
    p.add_argument("--list-brands", action="store_true", help="List all supported filament brands and exit")
    p.add_argument("--list-materials", metavar="BRAND", default="", help="List built-in materials for BRAND (e.g. sunlu, esun, elegoo, polymaker)")
    p.add_argument("--list-sunlu", action="store_true", help="List all supported SUNLU filament types and exit")
    p.add_argument("--list-colors", action="store_true", help="List all built-in filament colors and hex codes and exit")
    p.add_argument("--vendor", default="", help="Filament brand, e.g. SUNLU, eSUN, Elegoo, Polymaker, Overture, Hatchbox")
    p.add_argument("--material", default="", help="Material/finish, e.g. 'Silk PLA', 'Rapid PLA+', 'PolyTerra PLA'")
    p.add_argument("--base-material", default="", help="What an unlisted material is made of, e.g. PLA, PETG, ABS")
    p.add_argument("--color", default="", help="Color name, e.g. Pink, Silk Pink, Gold, Charcoal Black")
    p.add_argument("--hex", dest="color_hex", default="", help="Explicit #RRGGBB hex swatch override")
    p.add_argument("--no-default-color", action="store_true", help="Omit default_filament_colour so AMS slot color applies")
    p.add_argument("--name", default="", help="Optional full preset name override")
    p.add_argument("--bambu-dir", default="", help="Override Bambu Studio config directory (or set BAMBU_STUDIO_DIR)")
    p.add_argument("--printer", "--machine", dest="printer", nargs="+", default=[], metavar="PRINTER",
                   help="One or more printers, e.g. H3C H2S P1S, or a full name. Default: the one selected in Bambu Studio")
    p.add_argument("--nozzle", default="0.4", choices=("0.2", "0.4", "0.6", "0.8"), help="Nozzle size for short printer names (default 0.4)")
    p.add_argument("--label", default="", help="Nozzle range printed on the spool in Celsius, e.g. 200-230. It wins over every list")
    p.add_argument("--out", default="", metavar="FOLDER", help="Write preset files to import in Bambu Studio (File > Import > Import Configs). "
                   "Works without Bambu Studio on this computer and does not touch its folders")
    p.add_argument("--parent", default="", help="Override system parent preset name")
    p.add_argument("--nozzle-temp", type=int, default=None)
    p.add_argument("--nozzle-low", type=int, default=None)
    p.add_argument("--nozzle-high", type=int, default=None)
    p.add_argument("--bed-temp", type=int, default=None)
    p.add_argument("--flow-ratio", type=float, default=None)
    p.add_argument("--max-volumetric-speed", type=float, default=None)
    p.add_argument("--density", type=float, default=None)
    p.add_argument("--vitrification", type=int, default=None)
    p.add_argument("--cost", type=float, default=None)
    p.add_argument("--force", action="store_true", help="Replace a preset of the same name")
    p.add_argument("--dry-run", action="store_true", help="Print files without writing")
    return p


def print_brands() -> None:
    print(f"{'Brand':<16} {'Materials':<11} {'Flag Example'}")
    print("-" * 62)
    for key, display in BRAND_DISPLAY_NAMES.items():
        catalog, _ = get_brand_catalog(key)
        count = len(catalog) if catalog else 0
        print(f"{display:<16} {count:<11} --list-materials \"{display}\"")


def print_brand_materials(brand: str) -> int:
    brand_key = canonical_brand_key(brand)
    catalog, _ = get_brand_catalog(brand_key)
    if catalog is None:
        print(f"Unknown brand '{brand}'. Run --list-brands to see built-in brands.", file=sys.stderr)
        return 2
    display = BRAND_DISPLAY_NAMES.get(brand_key, brand)
    print(f"{display + ' Material':<22} {'Nozzle':<13} {'Bed':<6} {'MVS':<6} {'Parent Prefix':<24} {'Numbers from'}")
    print("-" * 100)
    for key in catalog:
        spec = resolve_material_spec(brand, key)
        temp_str = f"{spec['nozzle_temp']} ({spec['nozzle_low']}-{spec['nozzle_high']})"
        print(
            f"{spec['display']:<22} {temp_str:<13} {spec['bed_temp']:<6} "
            f"{spec['mvs']:<6} {spec['parent_prefix']:<24} {'the maker' if spec['origin'] == 'checked' else 'a list, not checked'}"
        )
    return 0


def print_sunlu_colors() -> None:
    print(f"{'Color Name':<34} {'Hex'}")
    print("-" * 44)
    for display_name, hex_code in ALL_COLORS.values():
        print(f"{display_name:<34} {hex_code}")


def main() -> int:
    try:
        return run()
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


def build_preset(args: argparse.Namespace, presets: dict[str, dict], machine: str, version: str) -> tuple[dict[str, object], dict, list[str]]:
    """One preset for one printer: (the JSON, the parent row, lines to report)."""
    brand_key = canonical_brand_key(args.vendor)
    vendor = BRAND_DISPLAY_NAMES.get(brand_key, args.vendor.strip())
    spec = resolve_material_spec(args.vendor, args.material, args.base_material)
    title = str(spec.get("display", args.material.strip()))
    names = [title, f"{vendor} {title}"]

    # The parent: Bambu's own preset for this brand, else Bambu's generic one for the material
    own = brand_preset(presets, names, machine)
    parent = args.parent or own or brand_preset(presets, [str(spec["parent_prefix"])], machine)
    if parent not in presets or machine not in presets[parent]["machines"]:
        raise ValueError(f"Bambu has no '{args.parent or spec['parent_prefix']}' preset for {machine}")
    base = presets[parent]

    # The temperatures: Bambu's brand preset, the maker, Bambu's brand preset on another printer, the list
    elsewhere = brand_preset(presets, names, None)
    if parent == own:
        start, origin = base, "Bambu's own preset for this brand"
    elif spec["origin"] == "checked":
        start, origin = None, f"the maker, {spec['checked']}"
    elif elsewhere:
        start, origin = presets[elsewhere], f"Bambu's preset for this brand on another printer, {elsewhere}"
    elif spec["origin"] == "list":
        start, origin = None, "a list nobody checked"
    else:
        start, origin = base, "Bambu's generic preset"
    if start is None:
        start = {"temp": spec["nozzle_temp"], "low": spec["nozzle_low"], "high": spec["nozzle_high"], "density": spec["density"]}
    temp, low, high = start["temp"], start["low"], start["high"]
    if args.label:
        label_low, label_high = parse_label(args.label)
        if label_low > high or label_high < low:
            raise ValueError(f"The spool says {label_low}-{label_high} C, but {title} runs at {low:g}-{high:g} C. Check the material, and that the label is Celsius")
        low, high = label_low, label_high
        temp = min(max(temp, low), high)
        origin += ", kept inside the range on the spool"
    low = args.nozzle_low if args.nozzle_low is not None else low
    high = args.nozzle_high if args.nozzle_high is not None else high
    if args.nozzle_temp is not None:
        temp, origin = args.nozzle_temp, "you"
        if args.label and not low <= temp <= high:
            raise ValueError(f"{temp} C is outside {low:g}-{high:g} C on the spool")
        low, high = min(low, temp), max(high, temp)
    if not 150 <= low <= temp <= high <= 350:
        raise ValueError(f"{temp:g} C with a range of {low:g}-{high:g} C cannot be right. Check the numbers")

    bed = args.bed_temp
    if bed is None and parent != own and spec.get("bed_checked"):
        bed = int(spec["bed_temp"])
    if bed is not None and not 0 <= bed <= 130:
        raise ValueError(f"A bed of {bed} C cannot be right")

    # The list's flow limits assume a 0.4 mm nozzle. Never go over Bambu's limit for this printer and nozzle, unless it was measured.
    flow = base["flow"] if parent == own or spec["origin"] == "generic" else min(float(spec["mvs"]), base["flow"])
    lines = []
    if args.max_volumetric_speed is not None:
        flow = args.max_volumetric_speed
        if flow > base["flow"]:
            print(f"warning: {flow:g} mm3/s is over the parent preset's {base['flow']:g}. Use it only if you measured it.", file=sys.stderr)

    name = args.name or " ".join(x for x in (title if title.lower().startswith(vendor.lower()) else f"{vendor} {title}", args.color.strip()) if x) + f" @{short_printer_suffix(machine)}"
    out: dict[str, object] = {
        "name": name,
        "from": "User",
        "version": version,
        "inherits": parent,
        "is_custom_defined": "0",
        "filament_settings_id": [name],
        "filament_vendor": [vendor],
        "compatible_printers": [machine],
    }

    # Only what differs from the parent goes in
    def put(value: float | None, was: float | None, *fields: str) -> None:
        if value is not None and value != was:
            for field in fields:
                out[field] = [f"{value:g}"]

    put(temp, base["temp"], "nozzle_temperature", "nozzle_temperature_initial_layer")
    put(low, base["low"], "nozzle_temperature_range_low")
    put(high, base["high"], "nozzle_temperature_range_high")
    put(flow, base["flow"], "filament_max_volumetric_speed")
    put(args.density if args.density is not None else start["density"], base["density"], "filament_density")
    put(bed, None, *(f"{plate}{layer}" for plate in ("eng_plate_temp", "hot_plate_temp", "textured_plate_temp") for layer in ("", "_initial_layer")))
    put(args.flow_ratio, None, "filament_flow_ratio")
    put(args.vitrification, None, "temperature_vitrification")
    put(args.cost, None, "filament_cost")
    color = resolve_color_hex(args.color, args.material, args.color_hex)
    if color and not re.fullmatch(r"#[0-9A-F]{6}", color.upper()):
        raise ValueError(f"'{color}' is not a color code like #1A2B3C")
    if color and not args.no_default_color:
        out["default_filament_colour"] = [color]

    lines += [
        name,
        f"  Parent: {parent}",
        f"  Nozzle: {temp:g} C, range {low:g}-{high:g} C (from {origin})",
        f"  Bed:    {bed if bed is not None else base['bed']:g} C, textured plate",
        f"  Flow:   up to {flow:g} mm3/s",
    ]
    if color:
        lines.append(f"  Color:  {color}")
    if not args.label and args.nozzle_temp is None:
        lines.append("  Check:  compare the range with the label on the spool. The label wins (--label)")
    if spec.get("notes"):
        lines.append(f"  Note:   {spec['notes']}")
    return out, base, lines


def run() -> int:
    args = build_parser().parse_args()
    if args.list_brands:
        print_brands()
        return 0
    if args.list_materials:
        return print_brand_materials(args.list_materials)
    if args.list_sunlu:
        return print_brand_materials("sunlu")
    if args.list_colors:
        print_sunlu_colors()
        return 0
    if not args.vendor or not args.material:
        print("error: --vendor and --material are required (or pass --list-brands / --list-materials / --list-colors)", file=sys.stderr)
        return 2
    if args.name and len(args.printer) > 1:
        raise ValueError("--name makes one preset. Use it with one printer")

    bambu_dir = detect_bambu_dir(args.bambu_dir)
    selected, user_id = "", ""
    if args.out and not (bambu_dir / "BambuStudio.conf").exists():
        presets, version = load_bundled_presets()
    else:
        user_id, version, selected = load_studio_context(bambu_dir)
        presets = load_local_presets(bambu_dir)
        if args.out and not presets:
            presets, version = load_bundled_presets()
    if not args.printer and not selected:
        raise ValueError("No printer selected. Pass --printer, e.g. --printer P1S")
    machines = list(dict.fromkeys(machine_name(p, args.nozzle, presets) for p in args.printer or [selected]))

    folder = Path(args.out).expanduser() if args.out else bambu_dir / "user" / user_id / "filament"
    # Build and check all of them first, so a mistake never leaves half a set
    jobs = []
    for machine in machines:
        preset, base, lines = build_preset(args, presets, machine, version)
        path = folder / f"{sanitize_filename(str(preset['name']))}.json"
        if not args.dry_run and not args.force and (path.exists() or path.with_name(path.stem + ".info").exists()):
            raise ValueError(f"'{path.name}' already exists. Pass --force to replace it, or --name for a new one")
        jobs.append((path, preset, base, lines))

    for path, preset, base, lines in jobs:
        text = json.dumps(preset, indent=4) + "\n"
        info = path.with_name(path.stem + ".info")
        info_text = f"sync_info = create\nuser_id = {user_id}\nsetting_id =\nbase_id = {base['id']}\nupdated_time = {int(time.time())}\n"
        print("\n".join(lines))
        if args.dry_run:
            print(f"=== {path} ===\n{text}", end="")
            if not args.out:
                print(f"=== {info} ===\n{info_text}", end="")
            continue
        folder.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        if not args.out:
            info.write_text(info_text, encoding="utf-8")
        print(f"  File:   {path}")
    if not args.dry_run:
        print("In Bambu Studio: File > Import > Import Configs, and pick the files." if args.out else "Quit and reopen Bambu Studio to load it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
