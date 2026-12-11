# Skovos CLI

Skovos is a terminal client for governed AI coding. Choose an installation method below, then run `skovos --version`. Interactive sessions use an agent API key from your organization's Skovos dashboard.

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
curl -fLO "https://github.com/haverAI/skovos-cli/releases/download/v2.8.0/skovos_2.8.0_${arch}.deb"
sudo apt install "./skovos_2.8.0_${arch}.deb"
```

**npm with Node.js 18 or newer**

```sh
npm install -g skovos
```

## Browser terminal

[Open Skovos in GitHub Codespaces](https://codespaces.new/haverAI/skovos-cli). Sign in to GitHub, create the codespace, open its terminal, and run `skovos --version`. The CLI runs in the hosted Linux workspace. GitHub applies the account's Codespaces quota and billing settings.

## Direct downloads

The archives include the runtime. Extract the whole archive, open a terminal in its directory and run `./skovos` on macOS or Linux, or `.\skovos.cmd` on Windows.

| Platform | Intel / AMD x64 | ARM64 |
| --- | --- | --- |
| macOS | [Intel Mac](https://github.com/haverAI/skovos-cli/releases/download/v2.8.0/skovos-2.8.0-macos-x64.tar.gz) | [Apple Silicon](https://github.com/haverAI/skovos-cli/releases/download/v2.8.0/skovos-2.8.0-macos-arm64.tar.gz) |
| Windows | [Windows x64](https://github.com/haverAI/skovos-cli/releases/download/v2.8.0/skovos-2.8.0-windows-x64.zip) | [Windows on Arm](https://github.com/haverAI/skovos-cli/releases/download/v2.8.0/skovos-2.8.0-windows-arm64.zip) |
| Linux | [Linux x64](https://github.com/haverAI/skovos-cli/releases/download/v2.8.0/skovos-2.8.0-linux-x64.tar.gz) | [Linux ARM64](https://github.com/haverAI/skovos-cli/releases/download/v2.8.0/skovos-2.8.0-linux-arm64.tar.gz) |

Compare downloaded files against [SHA256SUMS](https://github.com/haverAI/skovos-cli/releases/download/v2.8.0/SHA256SUMS). The release archives and Debian packages are unsigned.

## Docker

Download the Linux container for your Docker engine's architecture. Both archives load as `skovos-cli:2.8.0`.

- [Docker AMD64](https://github.com/haverAI/skovos-cli/releases/download/v2.8.0/skovos-2.8.0-docker-amd64.tar.gz)
- [Docker ARM64](https://github.com/haverAI/skovos-cli/releases/download/v2.8.0/skovos-2.8.0-docker-arm64.tar.gz)

```sh
docker load -i <downloaded-file>
docker run --rm skovos-cli:2.8.0 --version
```

For an interactive session, the following command mounts your current project at `/work` and passes through an agent key already set in your shell.

```sh
docker run --rm -it -v "$PWD:/work" -e HAVER_API_KEY skovos-cli:2.8.0
```

## Live Watcher

The `skovos watch` command in CLI 2.8.0 shows a synthetic demo. To follow a real local agent session, use the [Skovos Watcher release](https://github.com/haverAI/skovos-watcher-releases/releases).

On an Intel Mac, install the live session Watcher with Homebrew:

```sh
brew install haverAI/skovos/skovos-watcher
skovos-watcher
```
