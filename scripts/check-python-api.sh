#!/usr/bin/env bash
set -euo pipefail

if [[ $# != 6 ]]; then
  echo "Usage: $0 <candidate-package-dir> <baseline-package-dir|initial> <baseline-report.json|-> <report.json> <api-result-file> <api-evidence.sha256>" >&2
  exit 2
fi
candidate=$(realpath "$1")
baseline=$2
baseline_report=$3
report=$4
result_file=$5
evidence_file=$6
mkdir -p "$(dirname "$report")" "$(dirname "$result_file")" "$(dirname "$evidence_file")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/repo/src/openplexapi"
cp -a "$candidate"/. "$tmp/repo/src/openplexapi/"
git -C "$tmp/repo" init -q
if [[ "$baseline" == initial ]]; then
  uvx --from griffe==2.4.1 griffe dump -s "$tmp/repo/src" openplexapi -o "$tmp/current.json"
  jq -S 'walk(if type == "object" then del(.filepath, .lineno, .endlineno) else . end) | {api:.["openplexapi"],assessment:"initial-review-required",griffe:"2.4.1"}' "$tmp/current.json" > "$report"
  printf 'initial-review-required\n' > "$result_file"
else
  baseline=$(realpath "$baseline")
  baseline_report=$(realpath "$baseline_report")
  [[ -f "$baseline_report" ]] || { echo "Missing baseline Griffe report: $baseline_report" >&2; exit 1; }
  rsync -r --delete "$baseline/" "$tmp/repo/src/openplexapi/"
  git -C "$tmp/repo" add src/openplexapi
  git -C "$tmp/repo" -c user.name=test -c user.email=test@example.test commit -qm baseline
  baseline_commit=$(git -C "$tmp/repo" rev-parse HEAD)
  rsync -r --delete "$candidate/" "$tmp/repo/src/openplexapi/"
  uvx --from griffe==2.4.1 griffe dump -s "$tmp/repo/src" openplexapi -o "$tmp/current.json"
  set +e
  griffe_log=$(cd "$tmp/repo" && uvx --from griffe==2.4.1 griffe check -s src -a "$baseline_commit" --no-color openplexapi 2>&1)
  status=$?
  set -e
  case "$status" in
    0) assessment=compatible ;;
    1) assessment=breaking ;;
    *) printf '%s\n' "$griffe_log" >&2; exit "$status" ;;
  esac
  jq -n -S --arg assessment "$assessment" --arg griffe '2.4.1' --slurpfile baseline "$baseline_report" --slurpfile current "$tmp/current.json" '{assessment:$assessment,griffe:$griffe,baselineApi:$baseline[0]["api"],api:$current[0]["openplexapi"]} | walk(if type == "object" then del(.filepath, .lineno, .endlineno) else . end)' > "$report"
  printf '%s\n' "$assessment" > "$result_file"
fi
sha256sum "$report" > "$evidence_file"
