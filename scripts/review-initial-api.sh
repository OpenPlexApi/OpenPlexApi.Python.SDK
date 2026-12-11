#!/usr/bin/env bash
set -euo pipefail
if [[ $# != 7 ]]; then
  echo "Usage: $0 <initial-api-report.json> <reviewer> <required-bump:patch|minor|major> <candidate-version> <spec-sha256> <configuration-sha256> <source-tree-sha256>" >&2
  exit 2
fi
report=$(realpath "$1")
reviewer=$2
required=$3
version=$4
spec_sha=$5
config_sha=$6
source_sha=$7
[[ -n "$reviewer" && "$reviewer" != *$'\n'* ]] || { echo 'A named reviewer is required' >&2; exit 1; }
[[ "$required" =~ ^(patch|minor|major)$ ]] || { echo 'A reviewed initial bump is required' >&2; exit 1; }
[[ "$version" =~ ^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(-[0-9A-Za-z.-]+)?$ ]] || { echo 'Invalid candidate SemVer' >&2; exit 1; }
for digest in "$spec_sha" "$config_sha" "$source_sha"; do [[ "$digest" =~ ^[0-9a-f]{64}$ ]] || { echo 'Invalid SHA-256 input' >&2; exit 1; }; done
jq -e '.assessment == "initial-review-required" and .griffe == "2.4.1" and (.api.exports | length > 0)' "$report" >/dev/null
api_sha=$(sha256sum "$report" | cut -d' ' -f1)
output="$(dirname "$report")/python-api-impact.json"
 jq -n --arg reviewer "$reviewer" --arg version "$version" --arg required "$required" --arg api "$api_sha" --arg spec "$spec_sha" --arg config "$config_sha" --arg source "$source_sha" '{schemaVersion:1,reviewed:true,reviewer:$reviewer,candidateVersion:$version,baselineVersion:"initial",requiredBump:$required,apiAssessment:"initial-reviewed",apiEvidenceSha256:$api,specSha256:$spec,configurationSha256:$config,sourceTreeSha256:$source}' > "$output"
printf '%s\n' "$output"
