The standalone archives include Skovos CLI 2.8.0, its dependencies, and Node.js 24.24.0.

| Platform | Choose | Run after extraction |
| --- | --- | --- |
| macOS | `macos-arm64` for Apple Silicon, `macos-x64` for Intel | `./skovos --version` |
| Linux | `linux-x64` for AMD64, `linux-arm64` for AArch64 | `./skovos --version` |
| Windows | `windows-x64` for Intel/AMD, `windows-arm64` for Windows on Arm | `.\skovos.cmd --version` |
| Debian or Ubuntu | `.deb` matching the system's architecture | `sudo apt install ./skovos_2.8.0_amd64.deb` (use `arm64` for ARM) |
| Docker | `docker-amd64` or `docker-arm64` | `docker load -i <downloaded-file>`, then `docker run --rm skovos-cli:2.8.0 --version` |

Keep the extracted directory together. Run the launcher without arguments to start an interactive session. The portable archives and Debian packages are unsigned. SHA256SUMS contains the SHA-256 digest of each file.

The `skovos watch` command in this CLI runs a synthetic demo. The [live session Watcher](https://github.com/haverAI/skovos-watcher-releases/releases) has a separate release.
