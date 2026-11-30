"""Cached HTML must keep working across both previously deployed Material builds."""
import hashlib
from pathlib import Path
import unittest


# Unmodified files from each mkdocs-material wheel's material/templates/assets/.
# Keep them at their published URLs. Redirecting a hash to a new release can
# pair an old page with incompatible JS or a different search worker.
PUBLISHED = {
    # 9.7.0 (CI)
    "stylesheets/main.618322db.min.css": "618322db6e1d30518c6f3e35ff1ec26302b9f4bfc8487962ceab45c44a107ea7",
    "javascripts/bundle.e71a0d61.min.js": "fb5654dac1c958812125856e002fc4c0a2605f2da9834fe1fe4a6305df8e9eaf",
    "javascripts/workers/search.7a47a382.min.js": "b89930d6185a24d257c1e442881cf576d6a148ab35a95b145134535597740daf",
    # 9.7.6 (previous Pages deployment)
    "stylesheets/main.484c7ddc.min.css": "484c7ddccf764ac57a8f89781a99733dce01b8af53e12e9a4c2040667f1950af",
    "javascripts/bundle.79ae519e.min.js": "5908e9000b0e251a652d702ba341e243a1d9978bc30a75aff83f8ce55f4d2383",
    "javascripts/workers/search.2c215733.min.js": "cfb35333fafd6d2eb148eba21452849fb7fbde32fdfbf986836573f963106188",
}


class PublishedThemeAssetsTest(unittest.TestCase):
    def test_cached_pages_can_request_their_original_assets(self):
        assets = Path(__file__).resolve().parents[1] / "docs/assets"
        for name, digest in PUBLISHED.items():
            with self.subTest(name=name):
                self.assertEqual(hashlib.sha256((assets / name).read_bytes()).hexdigest(), digest)
