import hashlib
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from test_publisher import SKILL

sys.path.insert(0, str(SKILL / "scripts"))
import check_release_downloads as downloads


class DownloadTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        directory = Path(tmp.name)
        self.link = "https://github.com/example/demo/releases/latest/download/skill%20latest.zip"
        self.readme = directory / "README.md"
        self.readme.write_text(f"[Download]({self.link})", encoding="utf-8")
        self.asset = directory / "skill latest.zip"
        self.asset.write_bytes(b"release bytes")
        self.checksums = directory / "SHA256SUMS.txt"
        self.digest = hashlib.sha256(self.asset.read_bytes()).hexdigest()
        self.checksums.write_text(self.digest + "  skill latest.zip\n", encoding="utf-8")

    def check(self, online=False):
        return downloads.check_downloads(self.readme, "example/demo", self.checksums, online)

    def test_offline_validates_decoded_filename_without_network(self):
        with patch.object(downloads, "urlopen", side_effect=AssertionError):
            result = self.check()
        self.assertEqual(result["downloads"], [{"asset": self.asset.name, "sha256": self.digest}])

    def test_versioned_package_alone_does_not_satisfy_latest_link(self):
        self.asset.rename(self.asset.with_name("skill-v1.zip"))
        with self.assertRaises(FileNotFoundError):
            self.check()

    def test_missing_checksum_for_readme_alias(self):
        self.checksums.write_text(self.digest + "  skill-v1.zip\n")
        with self.assertRaisesRegex(ValueError, "absent from SHA256SUMS"):
            self.check()

    def test_wrong_local_alias_content(self):
        self.asset.write_bytes(b"other platform")
        with self.assertRaisesRegex(ValueError, "Local checksum mismatch"):
            self.check()

    def test_http_200_with_wrong_content_fails(self):
        response = io.BytesIO(b"other version")
        response.status = 200
        with patch.object(downloads, "urlopen", return_value=response) as request:
            with self.assertRaisesRegex(ValueError, "Public download"):
                self.check(online=True)
        request.assert_called_once_with(self.link, timeout=45)

    def test_release_page_alone_does_not_count_as_a_download(self):
        self.readme.write_text("https://github.com/example/demo/releases/latest")
        with self.assertRaisesRegex(ValueError, "No absolute latest download"):
            self.check()
