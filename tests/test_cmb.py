"""Checks for bin/cmb that need no Mac: the driver and cursor are replaced by small fakes.

They use the real cmm, from ../control-my-mac or the folder in CONTROL_MY_MAC.
"""
import json
import os
import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
CMM = pathlib.Path(os.environ.get("CONTROL_MY_MAC", ROOT.parent / "control-my-mac")) / "bin/cmm"
FAKE = '''#!/usr/bin/env python3
import json, os, pathlib, sys
home = pathlib.Path(os.environ["HOME"])
name = pathlib.Path(sys.argv[0]).name
if sys.argv[1:] == ["status"]:
    print("cua-driver daemon is running"); sys.exit()
stdin = sys.stdin.read()
with open(home / "log", "a") as f:
    f.write(json.dumps([name, sys.argv[1:], stdin]) + "\\n")
if name == "cua-driver":
    replies = json.loads((home / "replies").read_text())
    queue = replies.get(sys.argv[2], [{"status": "ok"}])
    out = queue.pop(0) if len(queue) > 1 else queue[0]
    (home / "replies").write_text(json.dumps(replies))
    print(json.dumps(out))
'''


def refusal(code):
    return {"status": "refused", "refusal": {"code": code, "message": code}}


@unittest.skipUnless(CMM.exists(), f"needs control-my-mac: {CMM}")
class Cmb(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = pathlib.Path(self.tmp.name)
        bindir = self.home / ".local/bin"
        bindir.mkdir(parents=True)
        for name in ("cua-driver", "cmm-cursor"):
            (bindir / name).write_text(FAKE)
            (bindir / name).chmod(0o755)
        shutil.copy(CMM, bindir / "cmm")
        self.replies({})

    def replies(self, value):
        (self.home / "replies").write_text(json.dumps(value))

    def cmb(self, *args, stdin=""):
        env = {**os.environ, "HOME": str(self.home)}
        env.pop("CMM_SESSION", None)
        return subprocess.run([str(ROOT / "bin/cmb"), *args], env=env, input=stdin, text=True, capture_output=True)

    def calls(self, tool):
        log = [json.loads(l) for l in (self.home / "log").read_text().splitlines()]
        return [json.loads(i) for n, a, i in log if n == "cua-driver" and a[1] == tool]

    def test_chrome_is_not_brought_forward_without_the_flag(self):
        self.replies({
            "get_browser_state": [refusal("browser_consent_required")],
            "browser_prepare": [refusal("background_unavailable")],
        })
        r = self.cmb("attach", "--pid", "5", "--window", "9")
        self.assertEqual(r.returncode, 1)
        self.assertIn("Ask the user first", r.stderr)
        self.assertEqual(self.calls("browser_prepare")[0]["delivery_mode"], "background")

    def test_new_tab_is_found_and_the_users_tab_is_shown_again(self):
        def state(*tabs):
            return {"mutation_allowed": True, "target_id": "b", "tabs": [
                {"tab_id": u, "url": u, "title": t, "active": on} for u, t, on in tabs]}
        mine, new = ("https://a.test/", "Mine", True), ("chrome://newtab/", "New Tab", True)
        self.replies({
            "get_browser_state": [state(mine), state(mine), state(new, (*mine[:2], False))],
            "get_window_state": [{"elements": [
                {"role": "AXRadioButton", "subrole": "AXTabButton", "label": "New Tab", "element_token": "s2:1"},
                {"role": "AXRadioButton", "subrole": "AXTabButton", "label": "Mine - Pinned", "element_token": "s2:2"},
                {"role": "AXButton", "label": "New Tab", "element_token": "s2:3"},
            ]}],
        })
        self.assertEqual(self.cmb("attach", "--pid", "5", "--window", "9").returncode, 0)
        r = self.cmb("new", "https://b.test/")
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "tab 0"), r.stderr)
        self.assertEqual([c["element_token"] for c in self.calls("click")], ["s2:3", "s2:2"])
        self.assertEqual(self.calls("browser_navigate")[0]["tab_id"], "chrome://newtab/")

    def test_inexact_browser_window_is_not_used(self):
        self.replies({"get_browser_state": [{"status": "ok", "mutation_allowed": False, "tabs": [], "target_id": "t"}]})
        self.assertEqual(self.cmb("attach", "--pid", "5", "--window", "9").returncode, 1)


if __name__ == "__main__":
    unittest.main()
