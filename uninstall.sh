#!/bin/sh
set -eu

destination="$HOME/.gemini/config/plugins/huangdou-meme"
if [ ! -e "$destination" ] && [ ! -L "$destination" ]; then
  printf '%s\n' '没有找到已安装的 huangdou-meme。'
  exit 0
fi

mkdir -p "$HOME/.Trash"
backup=$(mktemp -d "$HOME/.Trash/huangdou-meme.XXXXXXXX")
mv "$destination" "$backup/"
printf '已将插件移到废纸篓，可从这里找回：%s\n' "$backup/huangdou-meme"
