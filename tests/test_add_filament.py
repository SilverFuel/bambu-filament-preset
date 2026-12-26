"""Run: python3 -m unittest discover tests"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "add_filament.py"
MD5 = "\n# MD5 checksum 0123456789ABCDEF0123456789ABCDEF\n"


class AddFilament(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name)
        self.system = self.dir / "system" / "BBL" / "filament"
        self.system.mkdir(parents=True)
        self.preset("Generic PLA @base", instantiation="false", filament_max_volumetric_speed=["12", "20"])
        self.preset("Generic PLA @BBL P1S 0.4 nozzle", inherits="Generic PLA @base", compatible_printers=["Bambu Lab P1S 0.4 nozzle"])
        self.preset("Generic PLA @BBL P1S 0.2 nozzle", filament_max_volumetric_speed=["1.6"], compatible_printers=["Bambu Lab P1S 0.2 nozzle"])
        self.preset("Generic PETG @BBL P1S 0.4 nozzle", filament_max_volumetric_speed=["8"], compatible_printers=["Bambu Lab P1S 0.4 nozzle"])
        self.conf()

    def preset(self, name, **data):
        data = {"nozzle_temperature": ["220"], "nozzle_temperature_range_low": ["190"], "nozzle_temperature_range_high": ["240"],
                "textured_plate_temp": ["55"], "filament_density": ["1.24"], **data} if "inherits" not in data else data
        (self.system / f"{name}.json").write_text(json.dumps({"name": name, "setting_id": "X", **data}))

    def conf(self, machine="Bambu Lab P1S 0.4 nozzle", tail=""):
        data = {"app": {"preset_folder": "1", "version": "02.09.02.65"}, "presets": {"machine": machine}}
        (self.dir / "BambuStudio.conf").write_text(json.dumps(data, indent=4) + tail)

    def run_it(self, *args, material="PLA", vendor="Hatchbox"):
        r = subprocess.run([sys.executable, str(SCRIPT), "--bambu-dir", str(self.dir), "--vendor", vendor, "--material", material, *args],
                           capture_output=True, text=True)
        self.assertNotIn("Traceback", r.stderr)
        return r

    def written(self):
        files = list((self.dir / "user" / "1" / "filament").glob("*.json"))
        self.assertEqual(len(files), 1)
        return json.loads(files[0].read_text())

    def test_reads_windows_config_with_checksum_line(self):
        self.conf(tail=MD5)
        r = self.run_it()
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_flow_is_capped_by_the_parent(self):
        r = self.run_it()                                  # the list says 15, Bambu's preset says 12 and 20 for its two nozzles
        self.assertIn("up to 12 mm3/s", r.stdout)
        self.assertNotIn("filament_max_volumetric_speed", self.written())

    def test_small_nozzle_stays_slow(self):
        r = self.run_it("--machine", "Bambu Lab P1S 0.2 nozzle")
        self.assertIn("up to 1.6 mm3/s", r.stdout)
        self.assertNotIn("filament_max_volumetric_speed", self.written())

    def test_measured_flow_is_kept_with_a_warning(self):
        r = self.run_it("--max-volumetric-speed", "18")
        self.assertIn("warning", r.stderr)
        self.assertEqual(self.written()["filament_max_volumetric_speed"], ["18"])

    def test_unknown_material_is_not_pla(self):
        for vendor in ("Hatchbox", "Acme"):
            r = self.run_it(material="PEEK", vendor=vendor)
            self.assertEqual(r.returncode, 2)
            self.assertIn("Unknown material", r.stderr)
        self.assertFalse((self.dir / "user").exists())

    def test_base_material(self):
        self.run_it("--base-material", "petg", material="Galaxy", vendor="Acme")
        self.assertEqual(self.written()["inherits"], "Generic PETG @BBL P1S 0.4 nozzle")
        self.assertEqual(self.written()["name"], "Acme Galaxy @BBL P1S 0.4 nozzle")

    def test_does_not_replace_without_force(self):
        self.assertEqual(self.run_it().returncode, 0)
        self.assertEqual(self.run_it("--nozzle-temp", "205").returncode, 2)
        self.assertEqual(self.run_it("--nozzle-temp", "205", "--force").returncode, 0)
        self.assertEqual(self.written()["nozzle_temperature"], ["205"])

    def test_inland_uses_micro_centers_numbers(self):
        r = self.run_it(vendor="Microcenter Inland")
        out = self.written()
        self.assertEqual([out[k] for k in ("filament_vendor", "nozzle_temperature_range_low", "nozzle_temperature_range_high", "hot_plate_temp")],
                         [["Inland"], ["215"], ["230"], ["60"]])
        self.assertIn("from the maker", r.stdout)

    def test_finds_a_preset_named_after_another_printer(self):
        self.preset("Generic PLA @BBL X1C 0.2 nozzle", filament_max_volumetric_speed=["2"], compatible_printers=["Bambu Lab X1 0.2 nozzle"])
        self.run_it("--machine", "Bambu Lab X1 0.2 nozzle")
        self.assertEqual(self.written()["inherits"], "Generic PLA @BBL X1C 0.2 nozzle")

    def test_no_printer_selected(self):
        self.conf(machine="")
        self.assertIn("No printer selected", self.run_it().stderr)

    def test_bambus_own_brand_preset_comes_first(self):
        self.preset("Hatchbox PLA @BBL X1C", filament_max_volumetric_speed=["9"], nozzle_temperature=["208"], compatible_printers=["Bambu Lab P1S 0.4 nozzle"])
        r = self.run_it()
        out = self.written()
        self.assertEqual(out["inherits"], "Hatchbox PLA @BBL X1C")
        self.assertNotIn("nozzle_temperature", out)
        self.assertIn("208 C", r.stdout)

    def test_the_label_wins(self):
        self.run_it("--label", "195-202")
        out = self.written()
        self.assertEqual([out[k] for k in ("nozzle_temperature", "nozzle_temperature_range_low", "nozzle_temperature_range_high")], [["202"], ["195"], ["202"]])

    def test_a_label_that_does_not_fit_stops(self):
        for label in ("250-270", "392-446", "230-200", "hot"):
            self.assertEqual(self.run_it("--label", label).returncode, 2, label)
        self.assertEqual(self.run_it("--label", "190-220", "--nozzle-temp", "240").returncode, 2)
        self.assertFalse((self.dir / "user").exists())


class ImportFiles(unittest.TestCase):
    """--out: no Bambu Studio on this computer."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.out = Path(self._tmp.name) / "out"

    def run_it(self, *args):
        r = subprocess.run([sys.executable, str(SCRIPT), "--bambu-dir", str(self.out.parent / "none"), "--out", str(self.out), *args], capture_output=True, text=True)
        self.assertNotIn("Traceback", r.stderr)
        return r

    def test_several_printers_at_once(self):
        r = self.run_it("--vendor", "Inland", "--material", "PLA", "--color", "Black", "--printer", "H3C", "h2s", "X1C", "A1 mini")
        self.assertEqual(r.returncode, 0, r.stderr)
        files = sorted(self.out.iterdir())
        self.assertEqual([f.name for f in files], [f"Inland PLA Black @BBL {p} 0.4 nozzle.json" for p in ("A1 mini", "H2S", "H3C", "X1 Carbon")])
        out = json.loads(files[0].read_text())
        self.assertEqual(out["compatible_printers"], ["Bambu Lab A1 mini 0.4 nozzle"])
        self.assertNotIn("type", out)

    def test_one_bad_printer_writes_nothing(self):
        r = self.run_it("--vendor", "Inland", "--material", "PLA", "--printer", "H3C", "U1")
        self.assertEqual(r.returncode, 2)
        self.assertIn("Known printers", r.stderr)
        self.assertFalse(self.out.exists())

    def test_every_material_on_every_printer(self):
        sys.path.insert(0, str(SCRIPT.parent))
        import add_filament as a
        presets, version = a.load_bundled_presets()
        machines = {m for row in presets.values() for m in row["machines"]}
        made = 0
        for brand in a.BRAND_DISPLAY_NAMES:
            for material in a.get_brand_catalog(brand)[0]:
                args = a.build_parser().parse_args(["--vendor", brand, "--material", material])
                for machine in machines:
                    try:
                        out, base, _ = a.build_preset(args, presets, machine, version)
                    except ValueError as exc:
                        self.assertIn("Bambu has no", str(exc))
                        continue
                    made += 1
                    self.assertIn(machine, presets[out["inherits"]]["machines"])
                    self.assertLessEqual(float(out.get("filament_max_volumetric_speed", [base["flow"]])[0]), base["flow"])
        self.assertGreater(made, 8000)

    def test_checked_numbers_name_a_source_and_a_real_material(self):
        sys.path.insert(0, str(SCRIPT.parent))
        import add_filament as a
        for (brand, material), row in a.CHECKED.items():
            self.assertIn(material, a.get_brand_catalog(brand)[0])
            self.assertIn("https://", row["checked"])
            self.assertTrue(row["nozzle_low"] <= row["nozzle_temp"] <= row["nozzle_high"])


if __name__ == "__main__":
    unittest.main()
