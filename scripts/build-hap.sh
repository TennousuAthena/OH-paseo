#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd -P)"
MODE="${1:-debug}"
ARTIFACT_TARGET="${2:-universal}"
SIGNING="${3:-signed}"
EDITION="${4:-paseo}"
PACKAGE_FORMAT="${OHPASEO_PACKAGE_FORMAT:-hap}"
case "$MODE" in debug|release) ;; *) echo 'Usage: build-hap.sh [debug|release] [artifact-target] [signed|unsigned] [paseo|yunzhi]' >&2; exit 2 ;; esac
case "$SIGNING" in signed|unsigned) ;; *) echo 'Invalid signing output: use signed or unsigned' >&2; exit 2 ;; esac
case "$EDITION" in paseo|yunzhi) ;; *) echo 'Invalid edition: use paseo or yunzhi' >&2; exit 2 ;; esac
case "$PACKAGE_FORMAT" in hap|app) ;; *) echo 'Invalid package format: use hap or app' >&2; exit 2 ;; esac
[[ "$ARTIFACT_TARGET" =~ ^[a-z0-9-]+$ ]] || { echo 'Invalid artifact target' >&2; exit 2; }
# Serialize builds that can share native staging directories and Metro output.
mkdir -p "$ROOT_DIR/artifacts"
LOCK_DIR="$ROOT_DIR/artifacts/.harmonyos-build-lock"
mkdir "$LOCK_DIR" 2>/dev/null || { echo "A HarmonyOS build is already running (lock: $LOCK_DIR)" >&2; exit 1; }
PROJECT_DIR=""
cleanup() {
  if [[ "$PACKAGE_FORMAT" == app && "$SIGNING" == signed && "$MODE" == release &&
        "$PROJECT_DIR" == "$ROOT_DIR/artifacts/build/$EDITION" ]]; then
    rm -f "$PROJECT_DIR/build-profile.json5"
  fi
  rmdir "$LOCK_DIR"
}
trap cleanup EXIT
bash "$ROOT_DIR/scripts/prepare-paseo-snapshot.sh" "$EDITION"
if [[ "$PACKAGE_FORMAT" == app ]]; then
  PROJECT_DIR="$(python3 "$ROOT_DIR/scripts/prepare-harmonyos-edition.py" "$EDITION" "$SIGNING" --stage-paseo --build-mode "$MODE")"
else
  PROJECT_DIR="$(python3 "$ROOT_DIR/scripts/prepare-harmonyos-edition.py" "$EDITION" "$SIGNING" --build-mode "$MODE")"
fi
python3 "$ROOT_DIR/scripts/bundle-harmonyos-web.py" --edition "$EDITION" --project "$PROJECT_DIR"
VERSION="$(python3 "$ROOT_DIR/scripts/sync-app-version.py" --edition "$EDITION" --project "$PROJECT_DIR")"
cd "$PROJECT_DIR"
if [[ "$PACKAGE_FORMAT" == app ]]; then
  ./hvigorw assembleApp --mode project -p product=default -p "buildMode=$MODE" --no-daemon
else
  ./hvigorw assembleHap --mode module -p product=default -p "buildMode=$MODE" --no-daemon
fi
SUFFIX=""
[[ "$SIGNING" == unsigned ]] && SUFFIX="-unsigned"
ARTIFACT_NAME="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))[sys.argv[2]]["artifactName"])' "$ROOT_DIR/branding/editions.json" "$EDITION")"
OUTPUT="$ROOT_DIR/artifacts/$ARTIFACT_NAME-$VERSION-$ARTIFACT_TARGET-$MODE$SUFFIX.$PACKAGE_FORMAT"
if [[ "$PACKAGE_FORMAT" == app ]]; then
  # Hvigor keeps the unsigned pack alongside the signed output. Staging fixes
  # product.output.artifactName so selection cannot pick the wrong signature.
  cp "build/outputs/default/$ARTIFACT_NAME$SUFFIX.app" "$OUTPUT"
else
  cp "entry/build/default/outputs/default/entry-default-$SIGNING.hap" "$OUTPUT"
fi
shasum -a 256 "$OUTPUT"
