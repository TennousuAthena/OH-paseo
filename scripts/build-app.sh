#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
# App Packs are the Huawei store upload format. Unsigned packages support local
# checks; submission still requires the new application's release signing setup.
export OHPASEO_PACKAGE_FORMAT=app
exec bash "$ROOT_DIR/scripts/build-hap.sh" "${1:-release}" "${2:-universal}" "${3:-unsigned}" "${4:-yunzhi}"
