#!/bin/sh
set -eu
exec python3 -B -X utf8 "$(dirname -- "$0")/scripts/setup.py" uninstall
