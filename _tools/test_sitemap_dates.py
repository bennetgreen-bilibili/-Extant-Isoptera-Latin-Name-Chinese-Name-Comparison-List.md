"""Verify that sitemap dates follow page history and never the checkout timestamp."""
import unittest
from unittest.mock import patch

if __package__:
    from . import sitemap_dates
else:
    import sitemap_dates


class SitemapDates(unittest.TestCase):
    def setUp(self):
        self.pages = {
            "/": "index.md",
            "/fr/": "fr/index.md",
            "/fr/papers/": "fr/papers.md",
            "/fr/new/": "fr/new.md",
            "/fr/other/": "fr/other.md",
        }
        self.sources = {url: sitemap_dates.ROOT / name for url, name in self.pages.items()}

    def test_shallow_checkout_omits_dates(self):
        with patch.object(sitemap_dates.subprocess, "check_output", return_value=b"true\n"):
            self.assertEqual(sitemap_dates.page_dates(self.sources), {})

    def test_latest_committed_content_only(self):
        results = {
            "rev-parse": b"false\n",
            "ls-files": b"fr/index.md\0fr/papers.md\0fr/other.md\0index.md\0",
            "diff": b"fr/papers.md\0",
            "log": (b"\x019999-12-31\0\nfr/other.md\0"
                    b"\x012024-12-30\0\nindex.md\0fr/papers.md\0"
                    b"\x012024-12-24\0\nfr/index.md\0index.md\0fr/new.md\0"),
        }
        with patch.object(sitemap_dates.subprocess, "check_output",
                          side_effect=lambda command, cwd: results[command[1]]):
            self.assertEqual(sitemap_dates.page_dates(self.sources),
                             {"/": "2024-12-30", "/fr/": "2024-12-24"})


if __name__ == "__main__":
    unittest.main()
