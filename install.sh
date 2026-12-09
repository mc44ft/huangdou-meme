#!/bin/sh
set -eu

source_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
plugins_dir="$HOME/.gemini/config/plugins"
destination="$plugins_dir/huangdou-meme"

if [ -e "$destination" ] || [ -L "$destination" ]; then
  printf '%s\n' '已安装 huangdou-meme。请先运行 sh uninstall.sh，将旧版移到废纸篓。' >&2
  exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' '请先安装 Python 3，再重新运行安装脚本。' >&2
  exit 1
fi

mkdir -p "$plugins_dir"
staging=$(mktemp -d "$plugins_dir/.huangdou-meme.XXXXXXXX")
trap 'rm -rf -- "$staging"' EXIT
cp -R "$source_dir/assets" "$source_dir/rules" "$source_dir/scripts" \
  "$source_dir/skills" "$source_dir/logo.png" "$source_dir/mcp_config.json" \
  "$source_dir/plugin.json" "$staging/"
python3 -c 'import os, sys; os.rename(sys.argv[1], sys.argv[2])' "$staging" "$destination"

printf '%s\n' '安装完成。重启 Antigravity 后，在「Plugins → Installed」启用 huangdou-meme。'
