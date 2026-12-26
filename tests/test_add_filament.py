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
        self.preset("Generic PLA @base", filament_max_volumetric_speed=["12", "20"])
        self.preset("Generic PLA @BBL P1S 0.4 nozzle", inherits="Generic PLA @base", compatible_printers=["Bambu Lab P1S 0.4 nozzle"])
        self.preset("Generic PLA @BBL P1S 0.2 nozzle", filament_max_volumetric_speed=["1.6"], compatible_printers=["Bambu Lab P1S 0.2 nozzle"])
        self.preset("Generic PETG @BBL P1S 0.4 nozzle", filament_max_volumetric_speed=["8"], compatible_printers=["Bambu Lab P1S 0.4 nozzle"])
        self.conf()

    def preset(self, name, **data):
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
        self.run_it()
        self.assertEqual(self.written()["filament_max_volumetric_speed"], ["12"])

    def test_small_nozzle_stays_slow(self):
        self.run_it("--machine", "Bambu Lab P1S 0.2 nozzle")
        self.assertEqual(self.written()["filament_max_volumetric_speed"], ["1.6"])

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
        self.run_it(vendor="Microcenter Inland")
        out = self.written()
        self.assertEqual([out[k] for k in ("filament_vendor", "nozzle_temperature", "nozzle_temperature_range_low", "nozzle_temperature_range_high", "hot_plate_temp")],
                         [["Inland"], ["220"], ["215"], ["230"], ["60"]])

    def test_finds_a_preset_named_after_another_printer(self):
        self.preset("Generic PLA @BBL X1C 0.2 nozzle", filament_max_volumetric_speed=["2"], compatible_printers=["Bambu Lab X1 0.2 nozzle"])
        self.run_it("--machine", "Bambu Lab X1 0.2 nozzle")
        self.assertEqual(self.written()["inherits"], "Generic PLA @BBL X1C 0.2 nozzle")

    def test_no_printer_selected(self):
        self.conf(machine="")
        self.assertIn("No printer selected", self.run_it().stderr)


if __name__ == "__main__":
    unittest.main()
