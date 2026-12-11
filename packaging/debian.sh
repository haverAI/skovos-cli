#!/usr/bin/env bash
# Build from the portable archive already tested on this architecture.
set -euo pipefail
version=$1
arch=$2
case $arch in
  amd64) portable=linux-x64 ;;
  arm64) portable=linux-arm64 ;;
  *) exit 2 ;;
esac
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
mkdir -p "$stage"/{DEBIAN,opt/skovos-cli,usr/bin}
tar -xzf "dist/skovos-$version-$portable.tar.gz" -C "$stage/opt/skovos-cli" --strip-components=1
ln -s /opt/skovos-cli/skovos "$stage/usr/bin/skovos"
cat > "$stage/DEBIAN/control" <<META
Package: skovos
Version: $version
Architecture: $arch
Maintainer: Haver AI <will@haverai.com>
Depends: libc6 (>= 2.28), libstdc++6, libgcc-s1
Description: Governed AI coding and agent oversight in your terminal
Homepage: https://github.com/haverAI/skovos-cli
META
out="dist/skovos_${version}_${arch}.deb"
dpkg-deb --root-owner-group -Zgzip -z2 --build "$stage" "$out"
test "$(dpkg-deb -f "$out" Architecture)" = "$arch"
test "$(dpkg-deb -f "$out" Version)" = "$version"
