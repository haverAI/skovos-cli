# Skovos CLI

Skovos is a terminal client for governed AI coding. Choose an installation method below, then run `skovos --version`. The live Watcher reads local Claude Code and Codex sessions without a key. The coding assistant uses an agent API key from your organization's Skovos dashboard.

## Live Watcher

With Node.js 18 or newer, install or update [Skovos from npm](https://www.npmjs.com/package/skovos) and follow your most recent local Claude Code session.

```sh
npm install -g skovos
skovos watch
```

To choose a specific Claude Code or Codex session, pass the transcript path.

```sh
skovos watch /path/to/claude-session.jsonl
skovos watch --no-claude --codex /path/to/rollout.jsonl
```

Press `Ctrl+C` to quit. With the agent prompt enabled, you can also enter `/quit`. Use `skovos watch --demo` to play the scripted example. The older CLI 2.8.0 runs that example by default.

[Download the standalone Watcher](https://github.com/haverAI/skovos-watcher-releases/releases/tag/v0.1.0-preview.2) for Mac, Windows, or Linux.

To install only the Watcher, run `brew install haverAI/skovos/skovos-watcher` or, once the Windows bucket below is added, `scoop install skovos/skovos-watcher`. Launch it with `skovos-watcher`.

## Package managers

**Homebrew on macOS or Linux**

```sh
brew install haverAI/skovos/skovos
```

**Scoop on Windows**

```powershell
scoop bucket add skovos https://github.com/haverAI/skovos-cli
scoop install skovos/skovos
```

**Debian or Ubuntu**

```sh
arch=$(dpkg --print-architecture)
curl -fLO "https://github.com/haverAI/skovos-cli/releases/download/v2.8.1/skovos_2.8.1_${arch}.deb"
sudo apt install "./skovos_2.8.1_${arch}.deb"
```

**Install the exact 2.8.1 package from GitHub with npm**

```sh
npm install -g https://github.com/haverAI/skovos-watcher-releases/releases/download/v0.1.0-preview.2/skovos-2.8.1.tgz
```

## Browser terminal

[Open Skovos in GitHub Codespaces](https://codespaces.new/haverAI/skovos-cli). Sign in to GitHub, create the codespace, open its terminal, and run `skovos --version`. The CLI sees sessions inside the hosted Linux workspace. GitHub applies the account's Codespaces quota and billing settings.

## Direct downloads

The archives include the runtime. Extract the whole archive, open a terminal in its directory and run `./skovos` on macOS or Linux, or `.\skovos.cmd` on Windows.

| Platform | Intel / AMD x64 | ARM64 |
| --- | --- | --- |
| macOS | [Intel Mac](https://github.com/haverAI/skovos-cli/releases/download/v2.8.1/skovos-2.8.1-macos-x64.tar.gz) | [Apple Silicon](https://github.com/haverAI/skovos-cli/releases/download/v2.8.1/skovos-2.8.1-macos-arm64.tar.gz) |
| Windows | [Windows x64](https://github.com/haverAI/skovos-cli/releases/download/v2.8.1/skovos-2.8.1-windows-x64.zip) | [Windows on Arm](https://github.com/haverAI/skovos-cli/releases/download/v2.8.1/skovos-2.8.1-windows-arm64.zip) |
| Linux | [Linux x64](https://github.com/haverAI/skovos-cli/releases/download/v2.8.1/skovos-2.8.1-linux-x64.tar.gz) | [Linux ARM64](https://github.com/haverAI/skovos-cli/releases/download/v2.8.1/skovos-2.8.1-linux-arm64.tar.gz) |

Compare downloaded files against [SHA256SUMS](https://github.com/haverAI/skovos-cli/releases/download/v2.8.1/SHA256SUMS). The release archives and Debian packages are unsigned.

## Docker

Download the Linux container for your Docker engine's architecture. Both archives load as `skovos-cli:2.8.1`. Substitute `arm64` in the example for Arm. To follow local activity from a container, mount the session directory read-only and pass the transcript's container path to `watch`.

- [Docker AMD64](https://github.com/haverAI/skovos-cli/releases/download/v2.8.1/skovos-2.8.1-docker-amd64.tar.gz)
- [Docker ARM64](https://github.com/haverAI/skovos-cli/releases/download/v2.8.1/skovos-2.8.1-docker-arm64.tar.gz)

```sh
docker load -i skovos-2.8.1-docker-amd64.tar.gz
docker run --rm skovos-cli:2.8.1 --version
```

For an interactive session, the following command mounts your current project at `/work` and passes through an agent key already set in your shell.

```sh
docker run --rm -it -v "$PWD:/work" -e HAVER_API_KEY skovos-cli:2.8.1
```
