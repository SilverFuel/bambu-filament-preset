# SUNLU Filament Catalog & Bambu Studio Preset Reference

> Numbers in [checked-numbers.md](./checked-numbers.md) win over this page.

Complete reference for SUNLU 1.75 mm filament lines. Values for `PLA+`, `PLA+ 2.0`, `PLA Matte`, `Silk PLA+`, `PLA Marble`, and `Wood PLA` match Bambu Studio's built-in `system/BBL/filament/SUNLU/* @base.json` profiles where available; remaining lines use SUNLU's published specifications tuned for Bambu Lab printers (including X2D / H2D / A1 / P1 / X1).

## 1. Standard & High-Speed PLA

| SUNLU Type | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | Max Vol. Speed (mm³/s) | Density (g/cm³) | Vitrif. (°C) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **PLA** | Standard PLA, Basic PLA | `Generic PLA` | 215 | 190–230 | 55 | 0.98 | 15 | 1.24 | 55 | General-purpose PLA; AMS-friendly. |
| **PLA+** | PLA Plus, PLA Pro | `Generic PLA` | 220 | 200–235 | 55 | 1.00 | 12 | 1.23 | 54 | Built-in SUNLU base: 1.23 g/cm³, flow 1.0, MVS 12. |
| **PLA+ 2.0** | PLA Plus 2.0, PLA 2.0 | `Generic PLA High Speed` | 220 | 205–245 | 55 | 1.00 | 22 | 1.21 | 54 | Built-in SUNLU base: high-speed upgraded PLA+, MVS 22. |
| **PLA Meta** | Meta PLA | `Generic PLA` | 195 | 185–225 | 55 | 0.98 | 18 | 1.24 | 50 | Low-temp high-flow formula; use 190–200 °C for slow prints, up to 215–220 °C at high speed. |
| **High Speed PLA** | HS PLA, Rapid PLA | `Generic PLA High Speed` | 225 | 190–260 | 55 | 0.98 | 24 | 1.24 | 55 | Increase nozzle temp toward 230–245 °C for very high speeds (>250 mm/s). |
| **PLA Matte** | Matte PLA | `Generic PLA` | 220 | 205–245 | 55 | 0.98 | 21 | 1.30 | 54 | Built-in SUNLU base: 1.30 g/cm³, MVS 21, non-glossy finish. |

## 2. Aesthetic & Specialty PLA

| SUNLU Type | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | Max Vol. Speed (mm³/s) | Density (g/cm³) | Vitrif. (°C) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **Silk PLA** | Shiny Silk PLA, Single-Color Silk | `Generic PLA Silk` | 220 | 200–230 | 55 | 0.98 | 10 | 1.25 | 54 | Set outer wall speed 40–60 mm/s for maximum gloss; dry before printing. |
| **Silk PLA+** | Silk PLA Plus, Dual-Color Silk, Tri-Color Silk, Rainbow Silk | `Generic PLA Silk` | 230 | 205–235 | 55 | 0.98 | 16 | 1.25 | 54 | Built-in SUNLU base: 230 °C, MVS 16 (drop MVS to 10–12 for extra mirror gloss). |
| **Rainbow PLA** | Multicolor PLA, Gradient PLA | `Generic PLA` | 215 | 195–230 | 55 | 0.98 | 15 | 1.24 | 55 | Non-silk color-changing PLA; use `Silk PLA` or `Silk PLA+` for Silk Rainbow spools. |
| **PLA Marble** | Marble PLA | `Generic PLA` | 220 | 190–260 | 55 | 0.98 | 15 | 1.25 | 54 | Built-in SUNLU base: 1.25 g/cm³. Prefer ≥0.4 mm nozzle (avoid 0.2 mm). |
| **Wood PLA** | PLA Wood | `Generic PLA` | 215 | 195–260 | 55 | 1.00 | 16 | 1.10 | 54 | Built-in SUNLU base: 1.10 g/cm³. Mildly abrasive; hardened ≥0.4 mm nozzle recommended; dry well. |
| **Glow PLA** | Luminous PLA, Glow in the Dark PLA | `Generic PLA` | 220 | 200–240 | 55 | 0.98 | 14 | 1.26 | 54 | **Abrasive:** requires hardened steel nozzle; avoid AMS if spool is rough/brittle or monitor PTFE wear. |
| **Sparkle PLA** | Twinkling PLA, Glitter PLA | `Generic PLA` | 220 | 200–230 | 55 | 0.98 | 14 | 1.25 | 54 | Glitter-filled; use ≥0.4 mm nozzle (hardened recommended). |
| **PLA-CF** | PLA Carbon Fiber, PLA-CF15 | `Generic PLA-CF` | 230 | 215–245 | 55 | 0.98 | 12 | 1.29 | 55 | **Abrasive:** hardened steel nozzle required (≥0.4 mm, 0.6 mm ideal); dry at 50 °C / 8 h. |

## 3. PETG Family

| SUNLU Type | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | Max Vol. Speed (mm³/s) | Density (g/cm³) | Vitrif. (°C) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **PETG** | Standard PETG, PETG 2.0, Translucent PETG | `Generic PETG` | 245 | 220–260 | 70 | 0.95 | 12 | 1.27 | 70 | Dry at 65 °C / 6 h before printing; use glue stick as release agent on smooth plates. |
| **High Speed PETG** | HS PETG, Rapid PETG, PETG HF | `Generic PETG HF` | 250 | 230–265 | 70 | 0.95 | 18 | 1.27 | 70 | Higher flow formulation for fast printers. |
| **Matte PETG** | PETG Matte | `Generic PETG` | 245 | 225–255 | 70 | 0.95 | 12 | 1.27 | 70 | Dry thoroughly to avoid stringing and matte gloss banding. |
| **PETG-CF** | PETG Carbon Fiber, PETG-CF10 | `Generic PETG-CF` | 250 | 240–260 | 75 | 0.95 | 10 | 1.29 | 72 | **Abrasive:** hardened steel nozzle required (≥0.4 mm); dry at 70 °C / 6 h. |

## 4. Engineering Materials (ABS, ASA, PC, PA / Nylon)

| SUNLU Type | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | Max Vol. Speed (mm³/s) | Density (g/cm³) | Vitrif. (°C) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **ABS** | Standard ABS, ABS 2.0 | `Generic ABS` | 260 | 245–275 | 95 | 0.95 | 15 | 1.05 | 90 | **Enclosure + ventilation required.** Preheat chamber; keep cooling low. |
| **Easy ABS** | Low-Warp ABS | `Generic ABS` | 255 | 240–270 | 90 | 0.95 | 15 | 1.06 | 88 | Easier bed adhesion / lower warp than classic ABS; enclosure still recommended. |
| **High Speed ABS** | HS ABS | `Generic ABS` | 265 | 250–280 | 95 | 0.95 | 20 | 1.05 | 90 | High-flow ABS; enclosure + ventilation required. |
| **ASA** | Weatherproof ASA | `Generic ASA` | 260 | 240–270 | 95 | 0.95 | 15 | 1.07 | 90 | UV-resistant outdoor engineering filament; enclosure + ventilation required. |
| **PC** | Polycarbonate | `Generic PC` | 275 | 260–290 | 100 | 0.95 | 14 | 1.20 | 110 | Enclosed chamber + glue stick required; dry at 80 °C / 8 h. |
| **PC-ABS** | PC/ABS Blend | `Generic PC` | 270 | 255–285 | 100 | 0.95 | 14 | 1.13 | 100 | Tougher/easier to print than pure PC; enclosure + dry spool required. |
| **Easy PA** | Nylon, PA, PA6, PA12 | `Generic PA` | 265 | 250–280 | 80 | 0.95 | 10 | 1.14 | 70 | Very hygroscopic—dry at 80 °C / 12 h and print from dry box; enclosure required. |
| **PA-CF** | PA12-CF, PA12-CF20, PA6-CF, Nylon Carbon Fiber | `Generic PA-CF` | 275 | 260–290 | 85 | 0.95 | 10 | 1.20 | 85 | **Abrasive:** hardened steel nozzle (0.4–0.6 mm), enclosure, dry at 80 °C / 12 h; external spool recommended (not standard AMS). |
| **PA6-GF** | PA6-GF25, Nylon Glass Fiber | `Generic PA-CF` | 275 | 260–290 | 85 | 0.95 | 10 | 1.32 | 85 | **Abrasive:** hardened steel nozzle, enclosure, dry at 80 °C / 12 h; external spool recommended. |

## 5. Flexible (TPU)

| SUNLU Type | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | Max Vol. Speed (mm³/s) | Density (g/cm³) | Vitrif. (°C) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **TPU 95A** | TPU, Standard TPU | `Generic TPU` | 225 | 200–235 | 45 | 0.98 | 3.5 | 1.21 | 40 | **External spool only** (do not feed soft TPU through standard AMS); dry at 60 °C / 6 h. |
| **TPU 90A** | Soft TPU 90A | `Generic TPU` | 230 | 215–240 | 45 | 0.98 | 2.5 | 1.20 | 40 | Softer than 95A—**external spool only**, keep speeds ≤40 mm/s and minimal retraction. |
| **Silk TPU** | TPU Silk 95A | `Generic TPU` | 225 | 205–235 | 45 | 0.98 | 3.5 | 1.21 | 40 | Glossy flexible TPU; **external spool only**; slow outer walls for shine. |
| **High Speed TPU** | HS TPU 95A | `Generic TPU` | 230 | 210–240 | 45 | 0.98 | 6.0 | 1.21 | 40 | Higher-flow 95A TPU; **external spool only**. |

## 6. Support Filaments

| SUNLU Type | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | Max Vol. Speed (mm³/s) | Density (g/cm³) | Vitrif. (°C) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **PVA** | Water-Soluble Support | `Generic PVA` | 205 | 190–220 | 55 | 0.98 | 6.0 | 1.23 | 45 | Extremely moisture-sensitive; dry thoroughly before printing; dissolves in warm water. |
| **HIPS** | ABS Support | `Generic HIPS` | 240 | 225–255 | 95 | 0.95 | 12 | 1.04 | 85 | Dissolvable in D-Limonene; pairs with ABS; enclosed printer recommended. |

## Quick Selection Tips for Pasted Product Titles

- **"Shiny Silk" / "Silk Filament" (standard 1 kg):** use **Silk PLA** (`220 °C`, MVS `10`).
- **"Silk PLA+" / "Dual Color Silk" / "Tri-Color Silk" / "Rainbow Silk":** use **Silk PLA+** (`230 °C`, MVS `16` — or lower MVS to `10–12` for extra mirror gloss).
- **"PLA+ 2.0" / "Upgraded PLA+":** use **PLA+ 2.0** (`220 °C`, MVS `22`).
- **"PLA Meta" / "Low Temp PLA":** use **PLA Meta** (`195 °C`, MVS `18`).
- **"High Speed" / "Rapid" / "600mm/s":** use **High Speed PLA**, **High Speed PETG**, **High Speed ABS**, or **High Speed TPU** depending on base resin.
