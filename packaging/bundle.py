"""Package the public npm CLI and the official Node runtime on a native runner."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "dist"
NODE_VERSION = "v24.24.0"


def main():
    platform, arch, version, executable = json.loads(subprocess.check_output(
        ["node", "-p", "JSON.stringify([process.platform, process.arch, process.version, process.execPath])"],
        text=True,
    ))
    target = {"win32": "windows", "darwin": "macos", "linux": "linux"}[platform] + "-" + arch
    if target != sys.argv[1] or version != NODE_VERSION:
        raise SystemExit(f"Expected {sys.argv[1]} and {NODE_VERSION}, got {target} and {version}")
    windows = platform == "win32"
    launcher = "skovos.cmd" if windows else "skovos"
    cli_version = json.loads((HERE / "package.json").read_text())["dependencies"]["skovos"]
    name = f"skovos-{cli_version}-{target}"
    OUT.mkdir(exist_ok=True)
    with TemporaryDirectory() as temp:
        root = Path(temp) / name
        root.mkdir()
        for filename in ("package.json", "package-lock.json", "NODE-LICENSE"):
            shutil.copyfile(HERE / filename, root / filename)
        subprocess.run(
            ["npm.cmd" if windows else "npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund"],
            cwd=root, check=True, shell=windows,
        )
        helpers = Path("node_modules/skovos/vendor/ripgrep") / f"{arch}-{platform}"
        ripgrep = helpers / ("rg.exe" if windows else "rg")
        if not windows:
            # System-wide installs are read-only to the user who launches the CLI.
            (root / ripgrep).chmod(0o755)
        runtime = root / "runtime"
        runtime.mkdir()
        shutil.copy2(executable, runtime / ("node.exe" if windows else "node"))
        script = root / launcher
        if windows:
            script.write_bytes(b'@echo off\r\n"%~dp0runtime\\node.exe" "%~dp0node_modules\\skovos\\haver.js" %*\r\n')
        else:
            script.write_text(
                '#!/bin/sh\nset -eu\n'
                'entry=$0\n'
                'while [ -L "$entry" ]; do\n'
                '  dest=$(readlink "$entry")\n'
                '  case "$dest" in /*) entry=$dest ;; *) entry=$(dirname "$entry")/$dest ;; esac\n'
                'done\n'
                'root=$(CDPATH= cd -P "$(dirname "$entry")" && pwd)\n'
                'exec "$root/runtime/node" "$root/node_modules/skovos/haver.js" "$@"\n'
            )
            script.chmod(0o755)
        archive = shutil.make_archive(str(OUT / name), "zip" if windows else "gztar", temp, name)
        extracted = Path(temp) / "fresh install"
        shutil.unpack_archive(archive, extracted)
        cmd = str(extracted / name / launcher)
        def invoke(*args):
            return subprocess.check_output([cmd, *args], text=True, stderr=subprocess.STDOUT).strip()
        subprocess.run([str(extracted / name / ripgrep), "--version"], check=True)
        assert invoke("--version") == f"{cli_version} (Skovos)"
        assert "interactive terminal" in invoke("watch")
        print(f"Verified extracted archive for {target}")


if __name__ == "__main__":
    main()
