"""Protect the derived feed boundary and exact-hour snapshot semantics."""
import base64
import gzip
import hashlib
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from import_thermal_feed import allowed
from thermal_snapshots import archive_product, clock_slot


class ThermalFeedTest(unittest.TestCase):
    def test_only_derived_products_are_imported(self):
        for path in ('data/thermal/latest.json', 'data/frost/history/20261222.json',
                     'data/thermal/history/slots/20261223T100000Z/metrics.bin.gz'):
            self.assertTrue(allowed(path), path)
        for path in ('.github/workflows/operations.yml', 'data/thermal/raw.csv',
                     'data/frost/history/../../latest.json', 'src/main.js', '.env'):
            self.assertFalse(allowed(path), path)

    def test_clock_snapshot_requires_exact_observation_hour(self):
        slot = clock_slot(datetime(2026, 12, 23, 12, 20, tzinfo=ZoneInfo('Europe/Riga')))
        self.assertEqual((slot.hour, slot.minute), (12, 0))
        compressed = gzip.compress(bytes(4))
        metadata = {'data_time_utc': '2026-12-23T10:00:00Z', 'generated_at_utc': '2026-12-23T10:20:00Z',
                    'stale_after_hours': 9, 'cell_count': 1, 'classes': base64.b64encode(bytes([1, 1])).decode(),
                    'metrics_sha256': hashlib.sha256(compressed).hexdigest(), 'metrics': ['test'], 'version': 4}
        with tempfile.TemporaryDirectory() as directory:
            index, paths = archive_product(Path(directory), metadata, compressed, slot)
            self.assertIn('slot:20261223T100000Z', index['entries'])
            self.assertEqual(len(paths), 3)
            metadata['data_time_utc'] = '2026-12-23T09:00:00Z'
            with self.assertRaisesRegex(ValueError, 'exact hour'):
                archive_product(Path(directory), metadata, compressed, slot)


if __name__ == '__main__':
    unittest.main()
