#!/bin/sh
# sh scripts/harmonyos-charging-awake.sh run|stop|status HDC_TARGET
set -eu
state=/data/local/tmp/ohpaseo-screen-lock
remote=/data/local/tmp/ohpaseo-screen-lock.sh

# On-device cleanup also runs when the USB cable or wireless HDC disappears.
if [ "${1:-}" = device-watch ]; then
  # hidumper skips the service call when the device-side output is /dev/null.
  # A regular file provides a valid dump descriptor, also under nohup.
  screen_lock() { hidumper -s PowerManagerService -a "$1" > "$state/command-output"; }
  release() {
    if [ -f "$state/acquired" ]; then
      screen_lock -f
      rm -f "$state/acquired"
    fi
  }
  trap 'release; touch "$state/done"' EXIT
  trap 'exit 0' HUP INT TERM
  while [ ! -f "$state/stop" ]; do
    read -r stamp wired held < "$state/lease" || break
    now=$(date +%s)
    [ "$((now-stamp))" -le 14 ] || break
    if [ "$wired" = 0 ]; then
      release
    elif [ "$held" = 0 ] && [ "$(cat "$state/prior-lock")" = 0 ]; then
      touch "$state/acquired"
      screen_lock -t
    fi
    sleep 1
  done
  exit 0
fi

mode=${1:-}
target=${2:?Supply an explicit HDC target}
hdc=${HDC_BIN:-/Applications/DevEco-Studio.app/Contents/sdk/default/openharmony/toolchains/hdc}
device() { "$hdc" -t "$target" shell "$@"; }
source_value() { device hidumper -s BatteryService -a -i | sed -n 's/^pluggedType: *\([0-9]*\).*/\1/p' | head -1; }
power_state() { device hidumper -s PowerManagerService -a -s; }
lock_value() {
  device hidumper -s PowerManagerService -a -r |
    sed -n '/type=SCREEN name=PowerMgrKeepOnLock /s/.* state=\([01]\).*/\1/p' | head -1
}
timeout_value() { sed -n 's/.*ScreenOffTime: Timeout=\([-0-9]*\)ms.*/\1/p'; }
dread() { device cat "$1" | tr -d '\r\n'; }
flag() { device "test -f $1 && echo yes" | tr -d '\r\n'; }
status() {
  source=$(source_value); held=$(lock_value); power=$(power_state)
  [ -n "$source" ] && [ -n "$held" ] && [ -n "$(printf '%s\n' "$power" | timeout_value)" ] || return 1
  printf 'power source=%s, screen lock=%s\n' "$source" "$held"
  printf '%s\n' "$power" | sed -n '/Current State:/p;/ScreenOffTime: Timeout=/p;/Last Screen Off:/p'
}
renew() {
  case "$(source_value)" in 1|2) wired=1;; *) wired=0;; esac
  held=$(lock_value)
  case "$held" in 0|1) ;; *) return 1;; esac
  device "echo \$(date +%s) $wired $held > $state/next && mv $state/next $state/lease" >/dev/null
}
stop_session() {
  if [ "$(flag "$state/owner")" != yes ]; then status; return; fi
  device touch "$state/stop" >/dev/null
  for step in 1 2 3 4 5 6; do
    if [ "$(flag "$state/done")" = yes ]; then
      status
      [ "$(lock_value)" = "$(dread "$state/prior-lock")" ] &&
        [ "$(power_state | timeout_value)" = "$(dread "$state/original")" ]
      return
    fi
    sleep 1
  done
  echo 'Device has not confirmed releasing the charging session.' >&2
  return 1
}
case "$mode" in
  run)
    original=$(power_state | timeout_value); previous=$(lock_value)
    case "$original" in ''|*[!0-9-]*) echo 'Cannot read device sleep timeout.' >&2; exit 1;; esac
    case "$previous" in 0|1) ;; *) echo 'Cannot read the system screen wake lock.' >&2; exit 1;; esac
    token="$(date +%s)-$$"
    result=$(device "umask 077; if test -f $state/done; then rm -f $state/original $state/prior-lock $state/owner $state/lease $state/next $state/stop $state/done $state/command-output; rmdir $state; fi; if mkdir $state; then echo $original > $state/original; echo $previous > $state/prior-lock; echo $token > $state/owner; echo owned; fi" | tr -d '\r\n')
    [ "$result" = owned ] || { echo 'A charging-awake session already owns this device.' >&2; exit 1; }
    "$hdc" -t "$target" file send "$0" "$remote" >/dev/null
    renew
    device "nohup sh $remote device-watch </dev/null >/dev/null 2>&1 &" >/dev/null
    trap 'if [ "$(dread "$state/owner")" = "$token" ]; then stop_session || true; fi' EXIT
    trap 'exit 0' INT TERM HUP
    if [ "$wired" = 1 ]; then
      for step in 1 2 3 4 5; do
        [ "$(lock_value)" = 1 ] && break
        sleep 1
      done
      [ "$(lock_value)" = 1 ] || { echo 'System screen lock was not acquired.' >&2; exit 1; }
      case "$(power_state)" in *'Current State: AWAKE'*) ;; *) device power-shell wakeup >/dev/null;; esac
    fi
    status
    while [ "$(flag "$state/stop")" != yes ] && [ "$(flag "$state/done")" != yes ] &&
          [ "$(dread "$state/owner")" = "$token" ]; do
      renew
      sleep 2
    done ;;
  status) status ;;
  stop) stop_session ;;
  *) echo "Usage: $0 run|stop|status HDC_TARGET" >&2; exit 2 ;;
esac
