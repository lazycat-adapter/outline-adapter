"""Contract tests for outline-adapter (cloud.lazycat.app.outline)."""

from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


class AdapterContractTest(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        required = ['package.yml', 'lzc-manifest.yml', 'lzc-build.yml', 'lazycat-action.yml', 'icon.png', 'content/backup/backup.sh']
        for rel in required:
            self.assertTrue((ROOT / rel).is_file(), f"missing {rel}")

    def test_package_and_action_config(self) -> None:
        pkg = yaml.safe_load((ROOT / "package.yml").read_text(encoding="utf-8"))
        self.assertEqual(pkg.get("package"), 'cloud.lazycat.app.outline')
        self.assertTrue(pkg.get("version"))

        cfg = yaml.safe_load((ROOT / "lazycat-action.yml").read_text(encoding="utf-8"))
        self.assertEqual(cfg.get("version"), 2)
        self.assertEqual(cfg["build"]["compat_check"], "strict")
        self.assertEqual(cfg["images"][0]["service"], 'outline')
        self.assertEqual(cfg["images"][0]["delivery"]["mode"], "lazycat")
        self.assertFalse(cfg["stores"]["official"]["create_if_missing"])

    def test_manifest_upgrade_compatibility(self) -> None:
        mf = yaml.safe_load((ROOT / "lzc-manifest.yml").read_text(encoding="utf-8"))
        app = mf.get("application", {})
        self.assertEqual(app.get("subdomain"), 'outline')
        self.assertEqual(bool(app.get("multi_instance", False)), False)
        services = mf.get("services") or {}
        self.assertIn('outline', services)
        self.assertEqual(services['outline'].get("binds") or [], ['/lzcapp/var/data/${LAZYCAT_BOX_NAME}/outline/outline-data:/data/outline-data'])
        self.assertIn('redis', services)
        self.assertEqual(services['redis'].get("binds") or [], [])
        self.assertIn('postgres', services)
        self.assertEqual(services['postgres'].get("binds") or [], ['/lzcapp/var/data/${LAZYCAT_BOX_NAME}/outline/outline-pg:/var/lib/postgresql/data'])
        self.assertEqual(app.get("oidc_redirect_path"), "/auth/oidc.callback")
        self.assertTrue(bool(app.get("background_task")))
        self.assertEqual(mf["services"]["redis"]["image"], "registry.lazycat.cloud/tx1ee/library/redis:7f346df9cd82ade3")
        self.assertEqual(mf["services"]["postgres"]["image"], "registry.lazycat.cloud/tx1ee/library/postgres:555494fe13a011d8")


if __name__ == "__main__":
    unittest.main()
