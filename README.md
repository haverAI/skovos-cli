# Skovos CLI
Skovos is a terminal client for governed AI coding. Interactive use requires an agent API key from your organization's Skovos dashboard.

## Install with npm
```sh
npm install -g skovos
skovos --version
```

## Portable packages
The packaging workflow installs the locked public npm package, bundles its Node.js runtime, extracts the archive into a fresh directory, and checks the CLI and bundled ripgrep on each target. On macOS and Linux, run `./skovos` inside the extracted directory. On Windows, run `.\skovos.cmd`. Keep the extracted directory together.
