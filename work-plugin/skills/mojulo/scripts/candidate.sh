#!/usr/bin/env bash
# This evaluation path never invokes the normal registry bootstrap.
set -euo pipefail
if (( $# < 1 || $# > 2 )); then
  echo "Usage: candidate.sh WORKSPACE [F06B_KIT.zip]" >&2
  exit 2
fi
version=4.0.0-rc.3.f06b.1
digest=276f8612f40afc4b1862ff2bf74d2c2627f1605686c32ef7cf045ec7e6d1f295
workspace="$(cd -- "$1" && pwd -P)"
root="$workspace/.mojulo-rc/$version"
unset SQLITE_PATH MOJULO_DATA_DIR
export MOJULO_HOME="$root/state"
[[ "$(node -p 'process.versions.node.split(".")[0]')" == 24 ]] || { echo "Use Node 24." >&2; exit 2; }

verify() {
  local bins="$1/Mojulo-$version/studio/node_modules/.bin"
  [[ "$("$bins/mojulo" --version)" == "mojulo $version" ]] &&
    [[ "$("$bins/mojulo-world" --version)" == "$version" ]]
}

if [[ ! -e "$root" ]]; then
  [[ -f "${2:-}" ]] || { echo "Supply the local Mojulo-$version.zip kit." >&2; exit 2; }
  mkdir -p "$workspace/.mojulo-rc"
  stage="$(mktemp -d "$workspace/.mojulo-rc/.install.XXXXXXXX")"
  trap 'rm -rf -- "$stage"' EXIT
  python3 - "$2" "$stage" "$digest" <<'PY'
import hashlib, sys, zipfile
with open(sys.argv[1], 'rb') as kit:
    if hashlib.file_digest(kit, 'sha256').hexdigest() != sys.argv[3]:
        sys.exit('Wrong kit checksum. Use the F06B archive.')
    with zipfile.ZipFile(kit) as z:
        z.extractall(sys.argv[2])
PY
  export MOJULO_HOME="$stage/state"
  node "$stage/Mojulo-$version/install.mjs"
  verify "$stage" || { echo 'Installed CLI pair does not match the candidate.' >&2; exit 3; }
  mkdir -p "$stage/bin" "$stage/state"
  printf '{"version":"%s","sha256":"%s","selectedFrom":"local-kit"}\n' "$version" "$digest" > "$stage/mojulo-version.json"
  cat > "$stage/bin/mojulo-work" <<'RUN'
#!/usr/bin/env bash
set -euo pipefail
root="$(cd -- "$(dirname -- "$0")/.." && pwd -P)"
unset SQLITE_PATH MOJULO_DATA_DIR
export MOJULO_HOME="$root/state" MOJULO_HOST=chatgpt MOJULO_SURFACE=box
name=mojulo
if [[ "$(basename -- "$0")" == mojulo-world ]]; then name=mojulo-world; fi
exec "$root/Mojulo-4.0.0-rc.3.f06b.1/studio/node_modules/.bin/$name" "$@"
RUN
  chmod 755 "$stage/bin/mojulo-work"
  cp "$stage/bin/mojulo-work" "$stage/bin/mojulo-world"
  mv -T -- "$stage" "$root"
  trap - EXIT
  export MOJULO_HOME="$root/state"
fi
verify "$root" && [[ -x "$root/bin/mojulo-work" && -x "$root/bin/mojulo-world" ]] ||
  { echo "Incomplete or mismatched RC. Preserve its state and use a fresh workspace." >&2; exit 3; }
printf 'Mojulo %s ready\nlauncher=%s/bin/mojulo-work\nMOJULO_HOME=%s\n' "$version" "$root" "$MOJULO_HOME"
