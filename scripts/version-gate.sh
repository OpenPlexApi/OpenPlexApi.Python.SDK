#!/usr/bin/env bash
set -euo pipefail

if [[ $# != 9 ]]; then
  echo "Usage: $0 <impact.json> <baseline-version|initial> <candidate-version> <api-result> <spec-sha256> <config-sha256> <source-tree-sha256> <spec-bump> <commit-bump>" >&2
  exit 2
fi
impact=$1 baseline=$2 candidate=$3 api_result=$4 spec_sha=$5 config_sha=$6 source_sha=$7 spec_bump=$8 commit_bump=$9
[[ -f "$impact" ]] || { echo "Missing reviewed version-impact evidence: $impact" >&2; exit 1; }
for digest in "$spec_sha" "$config_sha" "$source_sha"; do [[ "$digest" =~ ^[0-9a-f]{64}$ ]] || { echo 'Invalid SHA-256 input' >&2; exit 1; }; done
[[ "$candidate" =~ ^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(-[0-9A-Za-z.-]+)?$ ]] || { echo 'Invalid candidate SemVer' >&2; exit 1; }
[[ "$(jq -er '.reviewed == true' "$impact")" == true ]] || { echo 'Version impact evidence is not reviewed' >&2; exit 1; }
[[ "$(jq -er '.candidateVersion | strings' "$impact")" == "$candidate" ]] || { echo 'Evidence candidate version mismatch' >&2; exit 1; }
[[ "$(jq -er '.baselineVersion | strings' "$impact")" == "$baseline" ]] || { echo 'Evidence baseline version mismatch' >&2; exit 1; }
[[ "$(jq -er '.specSha256 | strings' "$impact")" == "$spec_sha" ]] || { echo 'Evidence spec bundle mismatch' >&2; exit 1; }
[[ "$(jq -er '.configurationSha256 | strings' "$impact")" == "$config_sha" ]] || { echo 'Evidence generator/configuration mismatch' >&2; exit 1; }
[[ "$(jq -er '.sourceTreeSha256 | strings' "$impact")" == "$source_sha" ]] || { echo 'Evidence SDK source tree mismatch' >&2; exit 1; }
[[ "$(jq -er '.apiAssessment | strings' "$impact")" == "$api_result" ]] || { echo 'Evidence/API assessment mismatch' >&2; exit 1; }
api_evidence=$(jq -er '.apiEvidenceSha256 | strings' "$impact")
[[ "$api_evidence" =~ ^[0-9a-f]{64}$ ]] || { echo 'Missing Griffe/API review evidence digest' >&2; exit 1; }
required=$(jq -er '.requiredBump | strings' "$impact")
[[ "$required" =~ ^(none|patch|minor|major)$ ]] || { echo "Invalid requiredBump: $required" >&2; exit 1; }
if [[ "$baseline" == initial ]]; then
  [[ "$api_result" == initial-reviewed ]] || { echo 'First release requires explicit initial-reviewed API assessment' >&2; exit 1; }
  [[ "$required" != none ]] || { echo 'Initial release must carry a reviewed initial version assessment' >&2; exit 1; }
  printf 'required_bump=initial\napi_evidence_sha256=%s\n' "$api_evidence"
  exit 0
fi
[[ "$baseline" =~ ^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(-[0-9A-Za-z.-]+)?$ ]] || { echo 'Invalid baseline SemVer' >&2; exit 1; }
[[ "$api_result" == compatible || "$api_result" == breaking ]] || { echo 'API comparison must be compatible or breaking for an existing baseline' >&2; exit 1; }
for bump in "$spec_bump" "$commit_bump"; do
  case "$bump" in major) required=major ;; minor) [[ "$required" == major ]] || required=minor ;; patch) [[ "$required" == none ]] && required=patch ;; none) ;; *) echo "Invalid bump: $bump" >&2; exit 1 ;; esac
done
[[ "$api_result" != breaking ]] || required=major
oldmajor=${baseline%%.*}; rest=${baseline#*.}; oldminor=${rest%%.*}; oldpatch=${rest#*.}; oldpatch=${oldpatch%%-*}
major=${candidate%%.*}; rest=${candidate#*.}; minor=${rest%%.*}; patch=${rest#*.}; patch=${patch%%-*}
case "$required" in
  none) echo 'No SDK/spec/commit/API change; no candidate release is required' >&2; exit 1 ;;
  major) (( major > oldmajor )) || { echo "Candidate must increment major above $baseline" >&2; exit 1; } ;;
  minor) (( major > oldmajor || (major == oldmajor && minor > oldminor) )) || { echo "Candidate must increment minor above $baseline" >&2; exit 1; } ;;
  patch) (( major > oldmajor || (major == oldmajor && minor > oldminor) || (major == oldmajor && minor == oldminor && patch > oldpatch) )) || { echo "Candidate must advance $baseline" >&2; exit 1; } ;;
esac
printf 'required_bump=%s\napi_evidence_sha256=%s\n' "$required" "$api_evidence"
