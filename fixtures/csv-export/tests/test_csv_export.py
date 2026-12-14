import csv, io, sys, pathlib, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from exporter.csv_export import to_csv


def parse(text):
    return list(csv.reader(io.StringIO(text)))


class TestCsvExport(unittest.TestCase):
    def test_header_and_simple_rows(self):
        out = to_csv(["name", "city"], [["Ann", "Oslo"], ["Bo", "Rome"]])
        self.assertEqual(parse(out), [["name", "city"], ["Ann", "Oslo"], ["Bo", "Rome"]])

    def test_skips_short_rows(self):
        out = to_csv(["name", "city"], [["Ann"], ["Bo", "Rome"]])
        self.assertEqual(parse(out), [["name", "city"], ["Bo", "Rome"]])


if __name__ == "__main__":
    unittest.main()
