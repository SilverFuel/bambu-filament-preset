---
name: bambu-filament-preset
description: >-
  Creates and installs custom user filament presets directly into Bambu Studio on macOS,
  Windows, and Linux (with cloud-sync metadata) for the user's configured Bambu Lab
  printer and nozzle. Use when the user pastes a filament product name/link or asks to
  add a new filament brand, material, or color (e.g., SUNLU Silk PLA, Hatchbox Matte PLA,
  eSUN PETG) to their Bambu Lab printer or Bambu Studio.
---

# Bambu Filament Preset

Quickly adds a new filament brand, material, or color as a Bambu Studio user preset tuned for the user's configured Bambu Lab printer and nozzle—without needing GUI automation or touching running app state.

## What this skill can and cannot do

- **Does:** Creates the `.json` preset and `.info` sync-metadata files in Bambu Studio's user filament directory so the preset appears under **User Presets** and cloud-syncs on next launch.
- **Does not:** Physically load the spool or write AMS slot assignments directly to the printer (Bambu firmware blocks third-party writes in normal cloud mode). Always finish with the short 3-step handoff for Bambu Studio.

## Inputs to extract from the user's message

Parse what you can directly from the request (including pasted Amazon/store titles) and only ask if something essential is ambiguous:

- **Brand / Vendor** (e.g., `SUNLU`, `eSUN`, `Overture`, `Polymaker`, `Hatchbox`, `Bambu`)
- **Material & Finish** (e.g., `PLA`, `Silk PLA`, `Matte PLA`, `PLA+`, `High Speed PLA`, `PLA-CF`, `PETG`, `PETG HF`, `ABS`, `ASA`, `TPU 95A`)
- **Color** (e.g., `Silk Pink`, `Gold`, `Matte Black`) — used in the preset name and to suggest a hex color swatch
- **Optional overrides:** specific nozzle size (defaults to the active machine in `BambuStudio.conf`), temperature range printed on the spool, or spool price.

## Procedure

### 1. Inspect the user's Bambu Studio configuration

Locate `<bambu_dir>` based on the user's OS:

- **macOS:** `~/Library/Application Support/BambuStudio`
- **Windows:** `%APPDATA%\BambuStudio` (`C:\Users\<user>\AppData\Roaming\BambuStudio`)
- **Linux (native / AppImage):** `~/.config/BambuStudio` (or `$XDG_CONFIG_HOME/BambuStudio`)
- **Linux (Flatpak):** `~/.var/app/com.bambulab.BambuStudio/config/BambuStudio`

Read `<bambu_dir>/BambuStudio.conf` and extract:

- `app.preset_folder` → `<user_id>` (fall back to `default` if empty)
- `app.version` → `<studio_version>` (e.g., `02.09.02.65`)
- `presets.machine` → `<machine>` (e.g., `Bambu Lab X2D 0.4 nozzle`)

**Safety rules:**
- **Never** echo `access_code` or `user_access_code` from `BambuStudio.conf`.
- **Never** edit `BambuStudio.conf` directly—Bambu Studio overwrites it on exit and automatically discovers presets placed in `user/<user_id>/filament/`.

### 2. Pick the system parent preset and `base_id`

Check `<bambu_dir>/system/BBL/filament/` (or search `<bambu_dir>/system/BBL.json`) for the best system parent matching the user's `<machine>` (derive suffix from `<machine>`, e.g., `Bambu Lab X2D 0.4 nozzle` → `@BBL X2D 0.4 nozzle`):

| Filament type | Preferred system parent (with machine suffix) |
|---|---|
| Silk PLA / Silk PLA+ | `Generic PLA Silk @<printer>` |
| Standard PLA / PLA+ / Matte / Meta / Wood / Marble / Glow / Sparkle / Rainbow | `Generic PLA @<printer>` |
| High-Speed PLA / PLA+ 2.0 | `Generic PLA High Speed @<printer>` |
| PLA-CF | `Generic PLA-CF @<printer>` |
| PETG / Matte PETG | `Generic PETG @<printer>` |
| High-Speed PETG / PETG HF | `Generic PETG HF @<printer>` |
| PETG-CF | `Generic PETG-CF @<printer>` |
| ABS / Easy ABS / High-Speed ABS | `Generic ABS @<printer>` |
| ASA | `Generic ASA @<printer>` |
| PC / PC-ABS | `Generic PC @<printer>` |
| PA / Easy PA (Nylon) | `Generic PA @<printer>` |
| PA-CF / PA6-GF | `Generic PA-CF @<printer>` |
| TPU 95A / 90A / Silk / High-Speed (external) | `Generic TPU @<printer>` |
| TPU for AMS | `Generic TPU for AMS @<printer>` |
| PVA / HIPS (support) | `Generic PVA @<printer>` / `Generic HIPS @<printer>` |

- If Bambu Studio ships a vendor-specific preset for the user's exact printer (e.g., `SUNLU ... @<printer>`), prefer it as the parent; otherwise use the `Generic` match above.
- Read the chosen parent `.json` file to get its exact `setting_id` (used as `base_id` in the `.info` file) and confirm `<machine>` is in `compatible_printers`.
- Optionally check if a vendor `@base.json` exists under `system/BBL/filament/` (e.g., `SUNLU/SUNLU Silk PLA+ @base.json`) to borrow vendor-accurate `filament_density` and `temperature_vitrification`.

### 3. Choose material-tuned settings

Start from the parent preset and override only what differs. Use **1-element string arrays** (`["220"]`) for all filament setting overrides in user presets, even if the system parent uses multi-element arrays.

- **First** look in [references/checked-numbers.md](./references/checked-numbers.md): numbers from the makers' own pages. They win over the catalogs below, which are starting guesses. The range on the spool wins over everything.
- **For SUNLU & JAYO filaments:** read [references/sunlu-catalog.md](./references/sunlu-catalog.md) (33 SUNLU lines grounded in Bambu Studio's `SUNLU/* @base.json` profiles + SUNLU official specs; JAYO mirrors SUNLU).
- **For Tier 1 & Tier 2 brands:** read [references/brands-catalog.md](./references/brands-catalog.md) covering **eSUN, Elegoo, Polymaker (Panchroma & Fiberon), Overture, Hatchbox, JAYO, Inland, Creality, Anycubic, Eryone, Amolen, Cookiecad, Kingroon, and IIID Max** (15 built-in brands total).
- **For color hex swatches:** read [references/sunlu-colors.md](./references/sunlu-colors.md) (120+ SUNLU & brand signature hex codes in `add_filament.py`). Include `"default_filament_colour": ["#RRGGBB"]` in the preset JSON so Bambu Studio automatically sets the swatch color (omit it if the user prefers the preset to inherit whatever AMS slot color is active).
- **For other brands**, use the general defaults below (or override with spool/manufacturer specs):

| Material | Nozzle (°C) | Range (°C) | Bed (°C) | Flow | Max Vol. Speed (mm³/s) | Density (g/cm³) | Vitrification (°C) |
|---|---|---|---|---|---|---|---|
| Silk PLA | 220 | 200–230 | 55 | 0.98 | 10 | 1.25 | 54 |
| PLA / PLA+ | 215–220 | 190–230 | 55 | 0.98 | 15 | 1.24 | 55 |
| Matte PLA | 215–220 | 190–230 | 55 | 0.98 | 14 | 1.30 | 55 |
| PETG | 245–255 | 230–260 | 70 | 0.95 | 12 | 1.27 | 70 |
| ABS | 260–270 | 240–280 | 90 | 0.95 | 15 | 1.05 | 90 |
| ASA | 260–270 | 240–280 | 90 | 0.95 | 15 | 1.07 | 90 |
| TPU 95A | 225–230 | 210–240 | 35 | 0.98 | 3.5 | 1.21 | 40 |

### 4. Write the `.json` and `.info` files

**Preferred: files the user imports.** Safest, works on any computer, and makes several printers at once:

```bash
python3 <skill-dir>/scripts/add_filament.py --vendor "Inland" --material "PLA" --color "Black" \
  --printer H3C H2S P1S --label 215-230 --out <folder>
```

Ask for the printers and for the nozzle range on the spool (`--label`, Celsius). Tell the user where the numbers came from (the script says so), then: Bambu Studio > File > Import > Import Configs, and pick the files. Without `--out` the script writes into Bambu Studio's own folders, as described below.

You can either run the bundled helper script [add_filament.py](./scripts/add_filament.py) from this skill's directory (which automatically looks up all 15 built-in brands, material aliases, and color swatches; pass `--list-brands`, `--list-materials <brand>`, or `--list-colors` to inspect):

```bash
python3 <skill-dir>/scripts/add_filament.py \
  --vendor "SUNLU" \
  --material "PLA+ 2.0" \
  --color "Black"
```

Or write both files directly to `<bambu_dir>/user/<user_id>/filament/`:

**Safety checks the script makes (do the same when writing files by hand):**
- An unlisted material stops with an error. Ask what the spool is made of and pass `--base-material`. Never assume PLA.
- The flow limit never goes over the parent preset's `filament_max_volumetric_speed` for that printer and nozzle (a 0.2 mm nozzle is often under 2 mm³/s). Pass `--max-volumetric-speed` only for a measured value.
- An existing preset is not replaced without `--force`.

**Preset name format:** `<Vendor> <Material> <Color> @<short_printer>`
Example: `SUNLU Silk PLA Gold @BBL X2D 0.4 nozzle`

**`<Preset Name>.json`:**
```json
{
    "compatible_printers": [
        "<machine>"
    ],
    "default_filament_colour": ["<#RRGGBB>"],
    "eng_plate_temp": ["<bed_temp>"],
    "eng_plate_temp_initial_layer": ["<bed_temp>"],
    "filament_cost": ["<cost>"],
    "filament_density": ["<density>"],
    "filament_flow_ratio": ["<flow_ratio>"],
    "filament_max_volumetric_speed": ["<mvs>"],
    "filament_settings_id": ["<Preset Name>"],
    "filament_vendor": ["<Vendor>"],
    "from": "User",
    "hot_plate_temp": ["<bed_temp>"],
    "hot_plate_temp_initial_layer": ["<bed_temp>"],
    "inherits": "<System Parent Name>",
    "is_custom_defined": "0",
    "name": "<Preset Name>",
    "nozzle_temperature": ["<nozzle_temp>"],
    "nozzle_temperature_initial_layer": ["<nozzle_temp>"],
    "nozzle_temperature_range_high": ["<nozzle_high>"],
    "nozzle_temperature_range_low": ["<nozzle_low>"],
    "temperature_vitrification": ["<vitrification>"],
    "textured_plate_temp": ["<bed_temp>"],
    "textured_plate_temp_initial_layer": ["<bed_temp>"],
    "version": "<studio_version>"
}
```

**`<Preset Name>.info`:**
```ini
sync_info = create
user_id = <user_id>
setting_id =
base_id = <parent_setting_id>
updated_time = <current_unix_timestamp>
```

Setting `sync_info = create` with an empty `setting_id` tells Bambu Studio to register the new preset and upload it on next launch when cloud preset sync is enabled.

### 5. Verify and report to the user

1. Read back both written files to confirm valid JSON, matching `name` and `filament_settings_id`, valid `inherits`, and matching `base_id`.
2. Report:
   - Links to the created `.json` and `.info` files
   - Summary of key temperatures/speeds/flow settings
   - Suggested hex color swatch for the color
   - Reminder to **quit and reopen Bambu Studio**, select the preset under **Prepare → User Presets**, and assign the matching material/color on the **Device** tab for the AMS slot (or External Spool). Include finish-specific tips where relevant (e.g., 40–60 mm/s outer wall speed for glossy Silk PLA).
