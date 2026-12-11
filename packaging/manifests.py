"""Generate Homebrew and Scoop manifests from the checksum file for a release."""
import argparse
import json
from pathlib import Path
import re

parser = argparse.ArgumentParser()
parser.add_argument("checksums", type=Path)
parser.add_argument("tap", type=Path)
args = parser.parse_args()

root = Path(__file__).resolve().parent.parent
version = json.loads((root / "packaging/package-lock.json").read_text())["packages"]["node_modules/skovos"]["version"]
base = f"https://github.com/haverAI/skovos-cli/releases/download/v{version}"
digests = {}
for line in args.checksums.read_text().splitlines():
    digest, filename = line.split()
    if not re.fullmatch(r"[a-f0-9]{64}", digest) or filename in digests:
        raise ValueError(f"Invalid checksum entry for {filename}")
    digests[filename] = digest

def asset(target, extension):
    name = f"skovos-{version}-{target}.{extension}"
    return f"{base}/{name}", digests[name]

def brew_block(system, target):
    lines = [f"  on_{system} do"]
    for cpu, arch in (("arm", "arm64"), ("intel", "x64")):
        url, digest = asset(f"{target}-{arch}", "tar.gz")
        lines.extend((f"    on_{cpu} do", f'      url "{url}"', f'      sha256 "{digest}"', "    end"))
    lines.append("  end")
    return "\n".join(lines)

formula = f'''class Skovos < Formula
  desc "Governed AI coding and agent oversight in your terminal"
  homepage "https://github.com/haverAI/skovos-cli"
  version "{version}"

{brew_block("macos", "macos")}

{brew_block("linux", "linux")}

  def install
    libexec.install Dir["*"]
    bin.install_symlink libexec/"skovos"
  end

  test do
    assert_match "Follow the most recent", shell_output("#{{bin}}/skovos watch --help")
    assert_equal "#{{version}} (Skovos)", shell_output("#{{bin}}/skovos --version").strip
  end
end
'''
formula_dir = args.tap / "Formula"
formula_dir.mkdir(parents=True, exist_ok=True)
(formula_dir / "skovos.rb").write_text(formula)

architectures = {}
for key, arch in (("64bit", "x64"), ("arm64", "arm64")):
    target = f"windows-{arch}"
    url, digest = asset(target, "zip")
    architectures[key] = {"url": url, "hash": digest, "extract_dir": f"skovos-{version}-{target}"}
manifest = {
    "version": version,
    "description": "Governed AI coding and agent oversight in your terminal",
    "homepage": "https://github.com/haverAI/skovos-cli",
    "license": "MIT",
    "architecture": architectures,
    "bin": "skovos.cmd",
}
bucket = root / "bucket"
bucket.mkdir(exist_ok=True)
(bucket / "skovos.json").write_text(json.dumps(manifest, indent=4) + "\n")
