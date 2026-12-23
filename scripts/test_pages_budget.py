"""Keep the Pages artifact bounded without removing history from the repository."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build_pages


class PagesBudgetTest(unittest.TestCase):
    def test_only_immutable_history_is_offloaded(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            files = {'index.html': b'current page', 'src/archive-assets.js': b'/* loader */',
                     'data/thermal/latest.json': b'current thermal',
                     'data/thermal/history/v4/20261101/metrics.bin.gz': bytes(3000),
                     'data/operational/objects/snow/abc.json.gz': bytes(3000)}
            for name, value in files.items():
                path = output / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(value)
            with patch.object(build_pages, 'OUTPUT', output):
                omitted = build_pages.bound_archive(budget=2000)
            self.assertEqual(len(omitted), 2)
            self.assertTrue((output / 'data/thermal/latest.json').is_file())
            self.assertTrue((output / 'index.html').is_file())
            loader = (output / 'src/archive-assets.js').read_text(encoding='utf-8')
            self.assertIn('raw.githubusercontent.com/dboka/Izstrade_kutsmesli/main/', loader)
            self.assertIn('data/thermal/history/v4/20261101/metrics.bin.gz', loader)
            self.assertLess(sum(p.stat().st_size for p in output.rglob('*') if p.is_file()), 2000)


if __name__ == '__main__':
    unittest.main()
