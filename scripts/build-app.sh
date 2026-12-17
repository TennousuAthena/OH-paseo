#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
# Keep the store defaults. Public OH-Paseo builds must explicitly select
# release universal signed paseo and use their own release signing profile.
export OHPASEO_PACKAGE_FORMAT=app
exec bash "$ROOT_DIR/scripts/build-hap.sh" "${1:-release}" "${2:-universal}" "${3:-unsigned}" "${4:-yunzhi}"
