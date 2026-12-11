FROM node:24.24.0-bookworm-slim@sha256:115c0283a4266dd3efe6c0cd3841738842d8fd66fb8b4fd2eebbaee2ff7d27b8
LABEL org.opencontainers.image.source="https://github.com/haverAI/skovos-cli" \
      org.opencontainers.image.title="Skovos CLI" \
      org.opencontainers.image.version="2.8.1"
RUN apt-get update && apt-get install -y --no-install-recommends git ca-certificates \
    && rm -rf /var/lib/apt/lists/* && mkdir /work && chown node:node /work
WORKDIR /opt/skovos
COPY packaging/package.json packaging/package-lock.json ./
RUN npm ci --ignore-scripts --no-fund --no-audit && npm cache clean --force \
    && chmod +x node_modules/skovos/vendor/ripgrep/*-linux/rg
USER node
WORKDIR /work
ENTRYPOINT ["node", "/opt/skovos/node_modules/skovos/haver.js"]
