# /// script
# requires-python = ">=3.10"
# dependencies = ["tomlkit==0.15.3"]
# ///
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import tomlkit

path = Path(sys.argv[1]).resolve()
original = path.read_bytes() if path.exists() else b""
config = tomlkit.parse(original)
tui = config.setdefault("tui", tomlkit.table())
if tui.get("animations") is not False:
    tui["animations"] = False
    with TemporaryDirectory(dir=path.parent) as directory:
        temp = Path(directory) / "config.toml"
        temp.touch(mode=0o600)
        temp.write_text(tomlkit.dumps(config), encoding="utf-8")
        if (path.read_bytes() if path.exists() else b"") != original:
            sys.exit("Codex config changed during install. Retry the installer.")
        temp.replace(path)
