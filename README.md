# bambu-filament-preset

> Fork of [OMGitsLone/bambu-filament-preset](https://github.com/OMGitsLone/bambu-filament-preset) with a fix for Windows, safer defaults, numbers checked with the makers, and files you can import for several printers at once.

An Agent Skill for creating and installing custom user filament presets directly into **Bambu Studio** on **macOS, Windows, and Linux** (with cloud-sync `.info` metadata) for your configured Bambu Lab printer and nozzle.

Works across **Claude**, **ChatGPT / OpenAI Codex**, and **Gemini / Antigravity**.

Includes tuned catalogs for **15 popular filament brands** (**SUNLU**, **eSUN**, **Elegoo**, **Polymaker / Panchroma / Fiberon**, **Overture**, **Hatchbox**, **JAYO**, **Inland**, **Creality**, **Anycubic**, **Eryone**, **Amolen**, **Cookiecad**, **Kingroon**, and **IIID Max**) grounded in Bambu Studio's built-in `@base.json` profiles plus manufacturer specs, along with **120+ color hex swatches** and generic fallbacks for any other brand.

## What's included

- [`SKILL.md`](./SKILL.md) — Agent instructions, workflow, material defaults, safety rules, and verification steps.
- [`references/sunlu-catalog.md`](./references/sunlu-catalog.md) — Full SUNLU filament reference catalog (33 lines across PLA, PLA+, PLA+ 2.0, PLA Meta, High Speed PLA, Matte, Silk, Silk+, Rainbow, Marble, Wood, Glow, Sparkle, PLA-CF, PETG, High Speed/Matte PETG, PETG-CF, ABS/Easy ABS/High Speed ABS, ASA, PC/PC-ABS, Easy PA/PA-CF/PA6-GF, TPU 95A/90A/Silk/High Speed, PVA, HIPS).
- [`references/brands-catalog.md`](./references/brands-catalog.md) — Complete Tier 1 & Tier 2 brand catalogs for **eSUN, Elegoo, Polymaker (Panchroma & Fiberon), Overture, Hatchbox, JAYO, Inland, Creality, Anycubic, Eryone, Amolen, Cookiecad, Kingroon, and IIID Max**.
- [`references/sunlu-colors.md`](./references/sunlu-colors.md) — SUNLU & brand signature color swatches and `#RRGGBB` hex codes (120+ total in `add_filament.py`), automatically written into `"default_filament_colour"` in Bambu Studio presets.
- [`scripts/add_filament.py`](./scripts/add_filament.py) & [`scripts/brands_data.py`](./scripts/brands_data.py) — Zero-dependency Python 3 CLI helper that reads your active printer, user ID, and Bambu Studio version from `BambuStudio.conf`, resolves the matching system parent preset, `base_id`, brand/material profile, and color hex swatch, and writes both `.json` and `.info` files.
- [`install.sh`](./install.sh) & [`install.ps1`](./install.ps1) — One-command installers for macOS, Linux, and Windows (Claude Code, OpenAI Codex, Gemini CLI, Google Antigravity, and Claude Desktop/web ZIP bundles).
- [`prompts/web-chat-instructions.md`](./prompts/web-chat-instructions.md) — Ready-to-paste instructions for ChatGPT Custom GPTs / Projects and Gemini Gems.

---

## Install

### Option 1: One-line installer (`install.sh` / `install.ps1`)

**macOS & Linux** — install to all detected agents (or pass `--all`):

```bash
curl -fsSL https://raw.githubusercontent.com/SilverFuel/bambu-filament-preset/main/install.sh | bash -s -- --all
```

Or target specific platforms on macOS / Linux:

```bash
# Claude Code (~/.claude/skills/bambu-filament-preset)
curl -fsSL https://raw.githubusercontent.com/SilverFuel/bambu-filament-preset/main/install.sh | bash -s -- --claude

# ChatGPT / OpenAI Codex (~/.codex/skills/bambu-filament-preset)
curl -fsSL https://raw.githubusercontent.com/SilverFuel/bambu-filament-preset/main/install.sh | bash -s -- --codex

# Gemini CLI (~/.gemini/skills/bambu-filament-preset)
curl -fsSL https://raw.githubusercontent.com/SilverFuel/bambu-filament-preset/main/install.sh | bash -s -- --gemini

# Google Antigravity (~/.gemini/config/skills/bambu-filament-preset)
curl -fsSL https://raw.githubusercontent.com/SilverFuel/bambu-filament-preset/main/install.sh | bash -s -- --antigravity
```

**Windows (PowerShell)** — auto-detects installed agents (or download `install.ps1` and pass `-All`, `-Claude`, `-Codex`, `-Gemini`, `-Antigravity`, or `-Bundle`):

```powershell
irm https://raw.githubusercontent.com/SilverFuel/bambu-filament-preset/main/install.ps1 | iex
```

---

## Supported Operating Systems & Bambu Studio Paths

`scripts/add_filament.py` automatically detects your Bambu Studio config directory (override anytime with `--bambu-dir <path>` or `BAMBU_STUDIO_DIR`):

| OS | Default Bambu Studio Config Directory |
|---|---|
| **macOS** | `~/Library/Application Support/BambuStudio` |
| **Windows** | `%APPDATA%\BambuStudio` (`C:\Users\<user>\AppData\Roaming\BambuStudio`) |
| **Linux (Native / AppImage)** | `~/.config/BambuStudio` (or `$XDG_CONFIG_HOME/BambuStudio`) |
| **Linux (Flatpak)** | `~/.var/app/com.bambulab.BambuStudio/config/BambuStudio` |

### Option 2: `npx skills` (Claude Code, Codex, Gemini CLI)

```bash
# Interactive (pick agents)
npx skills@latest add SilverFuel/bambu-filament-preset -g

# Or target a specific agent directly
npx skills@latest add SilverFuel/bambu-filament-preset -g --agent claude-code
npx skills@latest add SilverFuel/bambu-filament-preset -g --agent codex
npx skills@latest add SilverFuel/bambu-filament-preset -g --agent gemini-cli
```

---

## Platform-by-Platform Guides

### Claude
- **Claude Code:** Run `./install.sh --claude` on macOS/Linux (or `.\install.ps1 -Claude` on Windows) or `npx skills@latest add SilverFuel/bambu-filament-preset -g --agent claude-code`. Claude Code can directly read `BambuStudio.conf` and install presets on your computer.
- **Claude Desktop / claude.ai (Skills upload):**
  1. Build the ZIP bundle:
     ```bash
     # macOS / Linux
     curl -fsSL https://raw.githubusercontent.com/SilverFuel/bambu-filament-preset/main/install.sh | bash -s -- --bundle
     ```
     ```powershell
     # Windows (from a clone of this repo)
     .\install.ps1 -Bundle
     ```
  2. Open **Claude → Settings → Capabilities → Skills → Upload skill** and upload `bambu-filament-preset.zip`.

### ChatGPT / OpenAI
- **Codex CLI / Codex Desktop App:** Run `./install.sh --codex` on macOS/Linux (or `.\install.ps1 -Codex` on Windows) or `npx skills@latest add SilverFuel/bambu-filament-preset -g --agent codex`. Codex can directly install presets into Bambu Studio on your computer.
- **ChatGPT Web / Desktop App (Custom GPT or Project):**
  1. Create a **Custom GPT** (**Explore GPTs → Create**) or a **ChatGPT Project**.
  2. Upload [`SKILL.md`](./SKILL.md), [`references/sunlu-catalog.md`](./references/sunlu-catalog.md), [`references/brands-catalog.md`](./references/brands-catalog.md), and [`references/sunlu-colors.md`](./references/sunlu-colors.md) as Knowledge files.
  3. Paste the prompt from [`prompts/web-chat-instructions.md`](./prompts/web-chat-instructions.md) into the instructions field.
  *(Because web ChatGPT cannot write directly to your computer's filesystem, it will generate the exact preset files and a copy-paste Terminal/PowerShell snippet to save them into Bambu Studio.)*

### Gemini
- **Google Antigravity:** Run `./install.sh --antigravity` on macOS/Linux (or `.\install.ps1 -Antigravity` on Windows).
- **Gemini CLI:** Run `./install.sh --gemini` on macOS/Linux (or `.\install.ps1 -Gemini` on Windows) or `npx skills@latest add SilverFuel/bambu-filament-preset -g --agent gemini-cli`.
- **Gemini Web (Gems):**
  1. Open **Gemini → Gem manager → New Gem**.
  2. Upload [`SKILL.md`](./SKILL.md), [`references/sunlu-catalog.md`](./references/sunlu-catalog.md), [`references/brands-catalog.md`](./references/brands-catalog.md), and [`references/sunlu-colors.md`](./references/sunlu-colors.md) as Knowledge files.
  3. Paste the prompt from [`prompts/web-chat-instructions.md`](./prompts/web-chat-instructions.md) into the Gem instructions.

---

## Quick CLI usage

List built-in brands, materials for any brand, or color hex swatches:

```bash
python3 scripts/add_filament.py --list-brands
python3 scripts/add_filament.py --list-materials "Polymaker"
python3 scripts/add_filament.py --list-materials "Elegoo"
python3 scripts/add_filament.py --list-colors
```

Preview a new preset without writing files (auto-resolves material specs + color swatch):

```bash
python3 scripts/add_filament.py --vendor "SUNLU" --material "Silk PLA" --color "Gold" --dry-run
python3 scripts/add_filament.py --vendor "Elegoo" --material "Rapid PLA+" --color "Black" --dry-run
python3 scripts/add_filament.py --vendor "Polymaker" --material "PolyTerra PLA" --color "Charcoal Black" --dry-run
```

Write a preset to Bambu Studio (optionally override the swatch with `--hex "#RRGGBB"` or omit it with `--no-default-color`):

```bash
python3 scripts/add_filament.py --vendor "eSUN" --material "PLA+" --color "Fire Engine Red"
```

Make files for several printers and import them yourself. This does not touch Bambu Studio's folders and works on any computer:

```bash
python3 scripts/add_filament.py --vendor "Inland" --material "PLA" --color "Black" \
  --printer H3C H2S P1S --label 215-230 --out presets
```

Then in Bambu Studio: **File > Import > Import Configs**, and pick the files.

- `--printer` takes one or more printers, `--nozzle` the nozzle size (0.4 if left out).
- `--label` is the nozzle range on the spool, in Celsius. It wins over every list, and it stops if it does not fit the material.

Where the numbers come from, first match wins: Bambu's own preset for the brand, [the maker's page](./references/checked-numbers.md) (22 materials so far), Bambu's preset for the brand on another printer, then the catalogs, which nobody has checked. The script says which one it used.

For a material that is not in the catalog, say what it is made of:

```bash
python3 scripts/add_filament.py --vendor "Acme" --material "Galaxy" --base-material "PETG" --color "Black"
```

The flow limit is capped at Bambu's own limit for your printer and nozzle. An existing preset is only replaced with `--force`.

Run the tests with `python3 -m unittest discover tests`. GitHub also runs them on Windows, macOS and Linux for every change.

Then quit and reopen Bambu Studio so it loads and cloud-syncs the new preset under **User Presets**.

## License

MIT
