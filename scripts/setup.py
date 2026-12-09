"""Install or back up the current user's Antigravity plugin."""
import argparse
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory, mkdtemp


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = "huangdou-meme"


def setup(action, user_dir, platform):
    config = user_dir / ".gemini" / "config"
    plugins = config / "plugins"
    destination = plugins / PLUGIN
    exists = destination.exists() or destination.is_symlink()

    if action == "install":
        if exists:
            raise FileExistsError("已安装 huangdou-meme。请先运行对应系统的卸载脚本备份旧版。")
        plugins.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(prefix=f".{PLUGIN}-", dir=plugins) as staging:
            staged = Path(staging) / PLUGIN
            staged.mkdir()
            for folder in ("assets", "rules", "scripts", "skills"):
                shutil.copytree(ROOT / folder, staged / folder)
            for filename in ("logo.png", "mcp_config.json", "plugin.json"):
                shutil.copy2(ROOT / filename, staged / filename)
            staged.rename(destination)
        print("安装完成。重启 Antigravity 后，在「Plugins → Installed」启用 huangdou-meme。")
    elif exists:
        backups = config / "plugin-backups" if platform == "win32" else user_dir / ".Trash"
        backups.mkdir(parents=True, exist_ok=True)
        backup = Path(mkdtemp(prefix=f"{PLUGIN}-", dir=backups)) / PLUGIN
        try:
            destination.rename(backup)
        except OSError:
            backup.parent.rmdir()
            raise
        print(f"已卸载。旧插件备份在 {backup}")
    else:
        print("没有找到已安装的 huangdou-meme。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["install", "uninstall"])
    try:
        setup(parser.parse_args().action, Path.home(), sys.platform)
    except OSError as error:
        sys.exit(str(error))
