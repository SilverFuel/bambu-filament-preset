# Tier 1 & Tier 2 Filament Brands Catalog (Bambu Studio Reference)

> Numbers in [checked-numbers.md](./checked-numbers.md) win over this page.

Tuned preset baselines for 14 popular third-party filament brands (in addition to [sunlu-catalog.md](./sunlu-catalog.md), making 15 brands total). Values for `eSUN PLA+`, `Overture PLA`, `Overture Matte PLA`, `PolyLite PLA`, and `PolyTerra PLA` match Bambu Studio's built-in system `@base.json` profiles where available; remaining lines use manufacturer specifications tuned for Bambu Lab printers.

---

## Tier 1 — Everyday & Amazon Favorites

### 1. eSUN
| Material | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | MVS (mm³/s) | Density | Vitrif. | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **PLA+** | PLA Plus | `Generic PLA` | 215 | 205–225 | 55 | 0.98 | 16 | 1.25 | 55 | Matches Bambu `eSUN PLA+ @base`: density 1.25, flow 0.98, MVS 16. |
| **PLA-HS** | High Speed PLA, ePLA-HS | `Generic PLA High Speed` | 220 | 210–235 | 55 | 0.98 | 22 | 1.24 | 55 | High-flow PLA for fast Bambu speeds. |
| **PLA-Matte** | ePLA-Matte, Matte PLA | `Generic PLA` | 210 | 190–230 | 55 | 0.98 | 15 | 1.32 | 55 | Lower temp keeps finish matte. |
| **PLA-Silk** | ePLA-Silk, Silk PLA, Magic Silk | `Generic PLA Silk` | 220 | 200–230 | 55 | 0.98 | 10 | 1.25 | 54 | Outer wall 40–60 mm/s for best gloss. |
| **PLA-Lite** | ePLA-Lite | `Generic PLA` | 215 | 190–225 | 55 | 0.98 | 16 | 1.23 | 55 | Easy-printing everyday PLA. |
| **ePLA-CF** | PLA-CF | `Generic PLA-CF` | 225 | 210–235 | 55 | 0.98 | 12 | 1.29 | 55 | Abrasive: hardened steel nozzle (≥0.4 mm) required. |
| **PETG** | Standard PETG | `Generic PETG` | 245 | 230–255 | 70 | 0.95 | 12 | 1.27 | 70 | Dry at 65 °C / 6 h before printing. |
| **PETG-HS** | High Speed PETG, ePETG+HS | `Generic PETG HF` | 250 | 235–260 | 70 | 0.95 | 18 | 1.27 | 70 | Dry thoroughly before high-speed printing. |
| **ABS+** | ABS Plus, eABS+ | `Generic ABS` | 255 | 240–270 | 95 | 0.95 | 15 | 1.06 | 90 | Enclosure + ventilation required; lower warp than classic ABS. |
| **ASA** | eASA | `Generic ASA` | 260 | 240–270 | 95 | 0.95 | 15 | 1.07 | 90 | UV-resistant outdoor filament; enclosure required. |
| **eTPU-95A** | TPU 95A, TPU | `Generic TPU` | 225 | 210–240 | 45 | 0.98 | 3.5 | 1.21 | 40 | External spool only (not standard AMS). |
| **ePA-CF** | PA-CF, Nylon CF | `Generic PA-CF` | 275 | 260–295 | 85 | 0.95 | 10 | 1.24 | 85 | Hardened nozzle, enclosure, dry at 80 °C / 12 h; external spool. |

### 2. Elegoo
| Material | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | MVS (mm³/s) | Density | Vitrif. | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **Rapid PLA+** | Rapid PLA Plus, HS PLA+ | `Generic PLA High Speed` | 220 | 200–235 | 55 | 0.98 | 22 | 1.24 | 55 | High-speed formula; thrives at 215–225 °C on Bambu printers. |
| **PLA** | Standard PLA | `Generic PLA` | 215 | 195–225 | 55 | 0.98 | 15 | 1.24 | 55 | Everyday standard PLA. |
| **PLA+** | PLA Plus | `Generic PLA` | 220 | 200–230 | 55 | 0.98 | 16 | 1.24 | 55 | Tougher than standard PLA. |
| **Matte PLA** | PLA Matte | `Generic PLA` | 210 | 190–225 | 55 | 0.98 | 15 | 1.30 | 55 | Non-glossy matte surface. |
| **Silk PLA** | Dual/Tri-Color Silk | `Generic PLA Silk` | 220 | 205–230 | 55 | 0.98 | 10 | 1.25 | 54 | Slow outer walls (40–60 mm/s) for maximum gloss. |
| **PLA-CF** | PLA Carbon Fiber | `Generic PLA-CF` | 225 | 210–240 | 55 | 0.98 | 12 | 1.29 | 55 | Abrasive: hardened steel nozzle required. |
| **Rapid PETG** | HS PETG, PETG HF | `Generic PETG HF` | 250 | 235–265 | 70 | 0.95 | 18 | 1.27 | 70 | Dry before printing (65 °C / 6 h). |
| **PETG Pro** | PETG | `Generic PETG` | 245 | 230–255 | 70 | 0.95 | 13 | 1.27 | 70 | Tough impact-resistant PETG. |
| **ABS** | Standard ABS | `Generic ABS` | 260 | 245–275 | 95 | 0.95 | 15 | 1.05 | 90 | Enclosure + ventilation required. |
| **ASA** | Weatherproof ASA | `Generic ASA` | 260 | 245–275 | 95 | 0.95 | 15 | 1.07 | 90 | UV-resistant outdoor filament; enclosure required. |
| **TPU 95A** | TPU | `Generic TPU` | 225 | 210–235 | 45 | 0.98 | 3.5 | 1.21 | 40 | External spool only (not standard AMS). |

### 3. Polymaker (incl. Panchroma & Fiberon)
| Material | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | MVS (mm³/s) | Density | Vitrif. | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **PolyLite PLA** | PLA, Panchroma PLA | `Generic PLA` | 215 | 190–230 | 55 | 0.95 | 15 | 1.24 | 55 | Matches Bambu `PolyLite PLA @base` (flow 0.95). |
| **PolyLite PLA Pro** | PLA Pro, PLA+ | `Generic PLA` | 220 | 190–230 | 55 | 0.96 | 16 | 1.24 | 55 | High toughness + stiffness. |
| **PolyTerra PLA** | Panchroma Matte, Matte PLA | `Generic PLA` | 210 | 190–230 | 55 | 0.98 | 14 | 1.31 | 55 | Matches Bambu `PolyTerra PLA @base` (density 1.31, flow 0.98); cardboard spool—use rim adapter in AMS if worn. |
| **Panchroma Silk** | PolyLite Silk, Silk PLA, Dual Silk | `Generic PLA Silk` | 220 | 200–230 | 55 | 0.98 | 11 | 1.25 | 54 | Slow outer walls (40–60 mm/s) for maximum sheen. |
| **Panchroma Glow** | Luminous PLA, Glow PLA | `Generic PLA` | 220 | 195–230 | 55 | 0.98 | 13 | 1.26 | 55 | Abrasive: hardened steel nozzle required. |
| **Panchroma Galaxy** | Starlight, Sparkle PLA | `Generic PLA` | 215 | 195–230 | 55 | 0.98 | 14 | 1.25 | 55 | Glitter/color-shifting finish; ≥0.4 mm nozzle. |
| **PolySonic PLA** | High Speed PLA, PolySonic PLA Pro | `Generic PLA High Speed` | 225 | 210–240 | 55 | 0.98 | 24 | 1.24 | 55 | High-speed formula tuned for 22–28 mm³/s. |
| **PolyMax PLA** | Tough PLA | `Generic PLA` | 215 | 195–230 | 55 | 0.96 | 15 | 1.24 | 55 | Nano-reinforced high impact resistance. |
| **PolyLite PETG** | PETG | `Generic PETG` | 245 | 230–255 | 70 | 0.95 | 12 | 1.27 | 70 | Dry thoroughly before printing. |
| **PolyLite ABS** | ABS | `Generic ABS` | 260 | 245–270 | 95 | 0.95 | 15 | 1.05 | 90 | Enclosure + ventilation required. |
| **PolyLite ASA** | ASA | `Generic ASA` | 260 | 245–270 | 95 | 0.95 | 15 | 1.07 | 90 | UV-resistant outdoor filament; enclosure required. |
| **PolyLite PC** | PC, PolyMax PC | `Generic PC` | 275 | 255–285 | 100 | 0.95 | 14 | 1.20 | 110 | Enclosure + glue stick + dry spool required. |
| **PolyFlex TPU95** | TPU 95A, PolyFlex TPU95-HF | `Generic TPU` | 225 | 210–235 | 45 | 0.98 | 3.5 | 1.21 | 40 | External spool only. |
| **Fiberon PA6-CF** | PolyMide PA6-CF, PA-CF | `Generic PA-CF` | 280 | 270–300 | 50 | 0.95 | 10 | 1.17 | 85 | Hardened nozzle, enclosure, dry at 80 °C / 12 h; external spool. |
| **Fiberon PA12-CF** | PolyMide PA12-CF | `Generic PA-CF` | 280 | 265–295 | 50 | 0.95 | 10 | 1.15 | 85 | Lower moisture uptake than PA6-CF; hardened nozzle + dry box. |
| **Fiberon PET-CF** | PET-CF17 | `Generic PETG-CF` | 280 | 270–300 | 80 | 0.95 | 10 | 1.29 | 80 | High-stiffness engineering CF; hardened nozzle + dry box. |

### 4. Overture
| Material | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | MVS (mm³/s) | Density | Vitrif. | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **PLA** | Standard PLA | `Generic PLA` | 215 | 190–225 | 55 | 0.98 | 15 | 1.20 | 55 | Matches Bambu `Overture PLA @base` (density 1.20, MVS 15). |
| **PLA Pro** | PLA+ | `Generic PLA` | 220 | 200–230 | 55 | 0.98 | 16 | 1.22 | 55 | Higher toughness than regular Overture PLA. |
| **Super PLA+** | High Speed PLA+ | `Generic PLA High Speed` | 220 | 200–235 | 55 | 0.98 | 21 | 1.22 | 55 | High-speed tougher PLA+. |
| **Matte PLA** | PLA Matte | `Generic PLA` | 215 | 190–225 | 55 | 0.98 | 16 | 1.22 | 55 | Matches Bambu `Overture Matte PLA @base` (density 1.22, MVS 16). |
| **Silk PLA** | Dual/Tri-Color Silk | `Generic PLA Silk` | 220 | 200–230 | 55 | 0.98 | 10 | 1.25 | 54 | Outer wall 40–60 mm/s for glossy finish. |
| **Rock PLA** | Marble PLA | `Generic PLA` | 215 | 190–225 | 55 | 0.98 | 14 | 1.25 | 55 | Speckled stone finish; prefer ≥0.4 mm nozzle. |
| **PETG** | Standard PETG | `Generic PETG` | 245 | 230–255 | 75 | 0.95 | 12 | 1.27 | 70 | Dry before printing; glue stick on smooth plates. |
| **ABS** | Standard ABS | `Generic ABS` | 260 | 245–275 | 95 | 0.95 | 15 | 1.05 | 90 | Enclosure + ventilation required. |
| **ASA** | Standard ASA | `Generic ASA` | 260 | 245–270 | 95 | 0.95 | 15 | 1.07 | 90 | UV-resistant; enclosure required. |
| **Easy Nylon** | PA, Nylon | `Generic PA` | 260 | 245–275 | 70 | 0.95 | 10 | 1.14 | 70 | Dry at 80 °C / 12 h; enclosure required. |
| **TPU 95A** | High Speed TPU, TPU | `Generic TPU` | 225 | 210–235 | 45 | 0.98 | 3.5 | 1.21 | 40 | External spool only. |

### 5. Hatchbox
| Material | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | MVS (mm³/s) | Density | Vitrif. | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **PLA** | Standard PLA, True PLA | `Generic PLA` | 210 | 185–220 | 55 | 0.98 | 15 | 1.24 | 55 | Very consistent tolerances; prints clean around 205–215 °C. |
| **Matte PLA** | PLA Matte | `Generic PLA` | 210 | 190–220 | 55 | 0.98 | 14 | 1.30 | 55 | Clean non-gloss finish. |
| **Silk PLA** | Shiny Silk PLA | `Generic PLA Silk` | 215 | 200–225 | 55 | 0.98 | 10 | 1.25 | 54 | Outer wall 40–60 mm/s for best luster. |
| **Wood PLA** | PLA Wood | `Generic PLA` | 210 | 190–220 | 55 | 0.98 | 13 | 1.15 | 54 | Mildly abrasive; ≥0.4 mm hardened nozzle recommended. |
| **PETG** | Standard PETG | `Generic PETG` | 245 | 230–255 | 70 | 0.95 | 12 | 1.27 | 70 | Dry before printing. |
| **ABS** | Standard ABS | `Generic ABS` | 255 | 235–265 | 95 | 0.95 | 15 | 1.05 | 90 | Enclosure + ventilation required. |
| **TPU 95A** | TPU | `Generic TPU` | 225 | 210–235 | 45 | 0.98 | 3.5 | 1.21 | 40 | External spool only. |

---

## Tier 2 — High-Speed, Budget & Specialty Aesthetic Brands

### 6. JAYO
SUNLU's sister brand — shares SUNLU's chemistry and print characteristics across PLA, PLA+, PLA+ 2.0, PLA Meta, High Speed PLA, Matte PLA, Silk PLA / Silk PLA+, Marble, Wood, PETG, High Speed PETG, ABS, ASA, and TPU 95A (see [sunlu-catalog.md](./sunlu-catalog.md) for the exact per-material parameters, automatically mirrored in `add_filament.py`).

### 7. Inland (Micro Center)
| Material | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | MVS (mm³/s) | Density | Vitrif. | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **PLA** | Standard PLA | `Generic PLA` | 220 | 215–230 | 60 | 0.98 | 15 | 1.17 | 55 | Micro Center house brand (frequently eSUN/Polymaker OEM). |
| **PLA Basic** | Basic PLA | `Generic PLA` | 220 | 210–230 | 55 | 0.98 | 15 | 1.24 | 55 | Micro Center lists 210–230 nozzle, 35–60 bed. |
| **PLA+** | PLA Plus | `Generic PLA` | 215 | 205–225 | 60 | 0.98 | 16 | 1.24 | 55 | Strong everyday PLA+. |
| **Tough PLA** | PLA Pro | `Generic PLA` | 220 | 210–230 | 60 | 0.98 | 16 | 1.24 | 55 | Higher impact strength. |
| **High Speed PLA+** | HS PLA, Rapid PLA | `Generic PLA High Speed` | 220 | 205–240 | 55 | 0.98 | 22 | 1.24 | 55 | High-flow formulation. |
| **Matte PLA** | PLA Matte | `Generic PLA` | 210 | 190–225 | 55 | 0.98 | 14 | 1.30 | 55 | Matte finish. |
| **Silk PLA** | Dual/Tri-Color Silk | `Generic PLA Silk` | 220 | 205–230 | 55 | 0.98 | 10 | 1.25 | 54 | Outer wall 40–60 mm/s for shine. |
| **Twinkling PLA** | Sparkle PLA, Glitter PLA | `Generic PLA` | 220 | 200–230 | 55 | 0.98 | 14 | 1.25 | 54 | Prefer ≥0.4 mm nozzle. |
| **Luminous PLA** | Glow PLA | `Generic PLA` | 220 | 200–235 | 55 | 0.98 | 13 | 1.26 | 54 | Abrasive: hardened steel nozzle required. |
| **PETG** | PETG+ | `Generic PETG` | 245 | 230–255 | 70 | 0.95 | 12 | 1.27 | 70 | Dry before printing. |
| **ABS** | Standard ABS | `Generic ABS` | 255 | 240–270 | 95 | 0.95 | 15 | 1.05 | 90 | Enclosure + ventilation required. |
| **ASA** | Standard ASA | `Generic ASA` | 260 | 240–270 | 95 | 0.95 | 15 | 1.07 | 90 | Enclosure required. |
| **TPU 95A** | TPU | `Generic TPU` | 225 | 210–235 | 45 | 0.98 | 3.5 | 1.21 | 40 | External spool only. |

### 8. Creality
| Material | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | MVS (mm³/s) | Density | Vitrif. | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **Hyper PLA** | Hyper Series PLA, High Speed PLA | `Generic PLA High Speed` | 220 | 190–235 | 55 | 0.98 | 23 | 1.24 | 55 | Fast-cooling high-flow PLA. |
| **Hyper PLA-CF** | PLA-CF | `Generic PLA-CF` | 225 | 210–240 | 55 | 0.98 | 14 | 1.29 | 55 | Abrasive: hardened nozzle required. |
| **Ender PLA+** | Ender-PLA+, PLA+ | `Generic PLA` | 215 | 195–225 | 55 | 0.98 | 16 | 1.24 | 55 | Budget everyday PLA+. |
| **CR-PLA** | Standard PLA | `Generic PLA` | 210 | 190–220 | 55 | 0.98 | 15 | 1.24 | 55 | Standard PLA. |
| **CR-Silk** | Silk PLA, Hyper Silk | `Generic PLA Silk` | 220 | 200–230 | 55 | 0.98 | 10 | 1.25 | 54 | Outer wall 40–60 mm/s for best gloss. |
| **CR-Matte** | Matte PLA | `Generic PLA` | 210 | 190–225 | 55 | 0.98 | 15 | 1.30 | 55 | Matte finish. |
| **Hyper PETG** | High Speed PETG | `Generic PETG HF` | 250 | 230–265 | 70 | 0.95 | 18 | 1.27 | 70 | Dry before printing. |
| **CR-PETG** | PETG | `Generic PETG` | 245 | 230–255 | 70 | 0.95 | 12 | 1.27 | 70 | Standard PETG. |
| **Hyper ABS** | High Speed ABS, ABS | `Generic ABS` | 260 | 240–275 | 95 | 0.95 | 18 | 1.05 | 90 | Enclosure + ventilation required. |
| **CR-TPU** | TPU 95A, TPU | `Generic TPU` | 225 | 210–235 | 45 | 0.98 | 3.5 | 1.21 | 40 | External spool only. |

### 9. Anycubic
| Material | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | MVS (mm³/s) | Density | Vitrif. | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **High Speed PLA** | HS PLA, Rapid PLA | `Generic PLA High Speed` | 220 | 190–235 | 55 | 0.98 | 22 | 1.24 | 55 | Tuned for high volumetric flow. |
| **PLA** | Standard PLA | `Generic PLA` | 215 | 195–225 | 55 | 0.98 | 15 | 1.24 | 55 | Standard PLA. |
| **PLA+** | PLA Plus | `Generic PLA` | 220 | 200–230 | 55 | 0.98 | 16 | 1.24 | 55 | Tougher PLA+. |
| **Pantone Matte PLA** | Matte PLA, PLA Matte | `Generic PLA` | 215 | 195–225 | 55 | 0.98 | 15 | 1.30 | 55 | Pantone-matched matte shades. |
| **Silk PLA** | Dual/Tri-Color Silk | `Generic PLA Silk` | 220 | 200–230 | 55 | 0.98 | 10 | 1.25 | 54 | Outer wall 40–60 mm/s for shine. |
| **PETG** | Standard PETG | `Generic PETG` | 245 | 230–255 | 70 | 0.95 | 12 | 1.27 | 70 | Dry before printing. |
| **High Speed PETG** | HS PETG | `Generic PETG HF` | 250 | 235–265 | 70 | 0.95 | 18 | 1.27 | 70 | Dry before printing. |
| **ABS** | Standard ABS | `Generic ABS` | 260 | 240–275 | 95 | 0.95 | 15 | 1.05 | 90 | Enclosure + ventilation required. |
| **ASA** | Standard ASA | `Generic ASA` | 260 | 240–270 | 95 | 0.95 | 15 | 1.07 | 90 | Enclosure required. |
| **TPU 95A** | TPU | `Generic TPU` | 225 | 210–235 | 45 | 0.98 | 3.5 | 1.21 | 40 | External spool only. |

### 10. Eryone
| Material | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | MVS (mm³/s) | Density | Vitrif. | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **PLA** | Standard PLA | `Generic PLA` | 210 | 190–225 | 55 | 0.98 | 15 | 1.24 | 55 | Everyday PLA. |
| **PLA+** | PLA Plus | `Generic PLA` | 215 | 200–230 | 55 | 0.98 | 16 | 1.24 | 55 | Improved toughness. |
| **High Speed PLA** | HS PLA, Hyper Speed PLA | `Generic PLA High Speed` | 220 | 200–240 | 55 | 0.98 | 22 | 1.24 | 55 | High-speed formula. |
| **Matte PLA** | Dual/Rainbow Matte | `Generic PLA` | 210 | 190–225 | 55 | 0.98 | 14 | 1.30 | 55 | Sensitive to excessive flow; keep MVS ≤15. |
| **Silk PLA** | Dual/Tri-Color Silk, Rainbow Silk | `Generic PLA Silk` | 215 | 200–230 | 55 | 0.98 | 11 | 1.25 | 54 | Outer wall 40–60 mm/s for maximum gloss. |
| **Sparkle PLA** | Galaxy PLA, Glitter PLA | `Generic PLA` | 215 | 195–225 | 55 | 0.98 | 14 | 1.25 | 54 | Prefer ≥0.4 mm nozzle. |
| **Glow PLA** | Luminous PLA | `Generic PLA` | 215 | 195–230 | 55 | 0.98 | 13 | 1.26 | 54 | Abrasive: hardened nozzle required. |
| **Marble PLA** | Stone PLA | `Generic PLA` | 215 | 195–225 | 55 | 0.98 | 14 | 1.25 | 54 | Prefer ≥0.4 mm nozzle. |
| **PLA-CF** | Carbon Fiber PLA | `Generic PLA-CF` | 225 | 210–240 | 55 | 0.98 | 12 | 1.29 | 55 | Abrasive: hardened nozzle required. |
| **PETG** | Standard PETG | `Generic PETG` | 240 | 225–250 | 70 | 0.95 | 12 | 1.27 | 70 | Dry before printing. |
| **TPU 95A** | TPU | `Generic TPU` | 220 | 205–235 | 45 | 0.98 | 3.5 | 1.21 | 40 | External spool only. |

### 11. Amolen
| Material | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | MVS (mm³/s) | Density | Vitrif. | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **Silk PLA** | Shiny Silk, Dual/Tri-Color Silk, Rainbow Silk | `Generic PLA Silk` | 215 | 200–230 | 55 | 0.98 | 11 | 1.25 | 54 | Famous for co-extrusion dual/tri-color silks; slow outer walls (40–60 mm/s). |
| **Glow PLA** | Glow in the Dark, Shining PLA | `Generic PLA` | 215 | 195–230 | 55 | 0.98 | 13 | 1.26 | 54 | Abrasive: hardened steel nozzle required. |
| **Marble PLA** | Stone PLA | `Generic PLA` | 215 | 195–225 | 55 | 0.98 | 14 | 1.25 | 54 | Prefer ≥0.4 mm nozzle. |
| **Wood PLA** | Walnut/Bamboo/Oak Wood | `Generic PLA` | 210 | 190–225 | 55 | 0.98 | 13 | 1.15 | 54 | Mildly abrasive; ≥0.4 mm hardened nozzle + dry spool. |
| **Sparkle PLA** | Galaxy, Starry, Glitter PLA | `Generic PLA` | 215 | 195–225 | 55 | 0.98 | 14 | 1.25 | 54 | Prefer ≥0.4 mm nozzle. |
| **PLA** | Standard PLA, Temp Color Change | `Generic PLA` | 210 | 190–225 | 55 | 0.98 | 15 | 1.24 | 55 | Standard & thermochromic PLAs. |
| **TPU 95A** | TPU | `Generic TPU` | 220 | 205–235 | 45 | 0.98 | 3.5 | 1.21 | 40 | External spool only. |

### 12. Cookiecad
| Material | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | MVS (mm³/s) | Density | Vitrif. | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **PLA** | Pastel PLA, Gradient PLA, Standard PLA | `Generic PLA` | 210 | 195–225 | 55 | 0.98 | 15 | 1.24 | 55 | Smooth pastel & custom color blends; 100% part cooling after layer 3. |
| **Elixir** | Silk PLA, Elixir PLA | `Generic PLA Silk` | 215 | 200–225 | 55 | 0.98 | 11 | 1.25 | 54 | Cookiecad's signature metallic/silk line; outer wall 40–60 mm/s. |
| **Matte PLA** | Matte | `Generic PLA` | 210 | 195–220 | 55 | 0.98 | 14 | 1.30 | 55 | Soft matte finish. |
| **Sparkle PLA** | Starlight, Glitter PLA | `Generic PLA` | 215 | 195–225 | 55 | 0.98 | 14 | 1.25 | 54 | Glitter-filled; ≥0.4 mm nozzle. |
| **TPU 95A** | TPU | `Generic TPU` | 220 | 205–235 | 45 | 0.98 | 3.5 | 1.21 | 40 | External spool only. |

### 13. Kingroon
| Material | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | MVS (mm³/s) | Density | Vitrif. | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **PLA** | Standard PLA | `Generic PLA` | 210 | 190–225 | 55 | 0.98 | 15 | 1.24 | 55 | Budget bulk PLA. |
| **PLA+** | PLA Plus | `Generic PLA` | 215 | 200–230 | 55 | 0.98 | 16 | 1.24 | 55 | Tougher budget PLA+. |
| **High Speed PLA** | HS PLA | `Generic PLA High Speed` | 220 | 200–240 | 55 | 0.98 | 21 | 1.24 | 55 | High-speed bulk PLA. |
| **Silk PLA** | Dual/Tri-Color Silk | `Generic PLA Silk` | 215 | 200–230 | 55 | 0.98 | 10 | 1.25 | 54 | Outer wall 40–60 mm/s for shine. |
| **Matte PLA** | PLA Matte | `Generic PLA` | 210 | 190–225 | 55 | 0.98 | 14 | 1.30 | 55 | Matte finish. |
| **PETG** | Standard PETG | `Generic PETG` | 240 | 225–255 | 70 | 0.95 | 12 | 1.27 | 70 | Dry before printing; drop 5 °C if stringy. |
| **High Speed PETG** | HS PETG | `Generic PETG HF` | 245 | 230–260 | 70 | 0.95 | 18 | 1.27 | 70 | Dry thoroughly before printing. |
| **ABS** | Standard ABS | `Generic ABS` | 255 | 240–270 | 95 | 0.95 | 15 | 1.05 | 90 | Enclosure + ventilation required. |
| **TPU 95A** | TPU | `Generic TPU` | 220 | 205–235 | 45 | 0.98 | 3.5 | 1.21 | 40 | External spool only. |

### 14. IIID Max
| Material | Aliases | System Parent Prefix | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | MVS (mm³/s) | Density | Vitrif. | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| **PLA+** | PLA Plus, Standard PLA | `Generic PLA` | 215 | 195–230 | 60 | 0.98 | 18 | 1.24 | 55 | US-made bulk PLA+; 60 °C bed works great on Textured PEI. |
| **Rapid PLA+** | High Speed PLA+ | `Generic PLA High Speed` | 220 | 205–235 | 60 | 0.98 | 22 | 1.24 | 55 | High-flow bulk PLA+. |
| **Silk PLA** | Shiny Silk | `Generic PLA Silk` | 220 | 200–230 | 60 | 0.98 | 10 | 1.25 | 54 | Outer wall 40–60 mm/s for gloss. |
| **PETG** | Standard PETG | `Generic PETG` | 245 | 230–255 | 75 | 0.95 | 12 | 1.27 | 70 | Dry before printing. |
| **ABS** | Standard ABS | `Generic ABS` | 255 | 240–270 | 95 | 0.95 | 15 | 1.05 | 90 | Enclosure + ventilation required. |
| **ASA** | Standard ASA | `Generic ASA` | 260 | 240–270 | 95 | 0.95 | 15 | 1.07 | 90 | Enclosure required. |
