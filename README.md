# OpenPlexApi Python SDK

Generated Python client for OpenPlex API. Package versions are independently managed from spec versions.

## Install

```sh
python -m pip install openplexapi
```

Generated service clients accept endpoint configuration and transport settings. Configure PMS and hosted service clients separately; never reuse an account token across clients unintentionally.

## Candidate lifecycle

Dispatch Candidate with a published `spec_tag`; it verifies the immutable bundle and uses OpenAPI Generator 7.28.0 pinned by SHA-256. Candidate artifacts include generated source, wheel and provenance. The publish workflow retains an unconditional rejection gate until full generated-package acceptance passes; do not bypass it. Once enabled, publication verifies candidate run provenance and checksums, commits the exact generated source, tags it, attaches checksummed release assets, and verifies PyPI file digests before marking the result published. Callback and release-proposal workflows require the fine-grained `RELEASE_TOKEN`; publication also uses the protected `sdk-release` environment.

Candidate input `api_review_evidence` may bind an assistant or human compatibility assessment to the exact API report, spec bundle, generator configuration, source digest, and SDK version. It is not a human-only approval; manual workflow dispatch remains required before publication.

PyPI authentication uses Trusted Publishing, not `PYPI_TOKEN`: register project `openplexapi`, owner `OpenPlexApi`, repository `OpenPlexApi.Python.SDK`, workflow `publish.yml`, environment `sdk-release`. The environment has no required reviewers; manually starting the publish workflow is the approval. GitHub's short-lived OIDC identity authenticates the official PyPA publishing action. Cross-repository `RELEASE_TOKEN` is separate and is not a PyPI credential.

Python >=3.11. Tracked generator templates correct scalar-alias conversion and reserved enum identifiers; a supporting template emits the Pydantic scalar alias module. These changes preserve wire values without rewriting emitted source. The built wheel imports in isolation and the focused strict-integer/null/nested-model tests pass. Griffe comparison and digest-bound version review are prepared, but the complete candidate-to-registry flow has not been rehearsed and publication remains held. Candidates resolve the previous release automatically and emit unreviewed evidence; a committed `version-impact.review.json`, not a persistent reviewer-name variable, is required to approve those exact inputs. XML and WebSocket upgrade handling are not added as custom facades.

## Verified locally

Clean generation from the checksum-verified spec `v0.3.0` builds and installs as a wheel. Eight focused tests pass: scalar and nested-model decoding, strict integer validation, enum wire values, version floors, deterministic API evidence and the initial review-to-version-gate roundtrip. Workflow provenance checks reject wrong attempts, failed runs and wrong branches. Live GitHub/registry rehearsal remains pending; publication is not activated.

The post-push audit added mixed-case `guid`/`Guid` and `rating`/`Rating` roundtrip coverage, corrected patch-floor handling, and froze publication archives in the candidate. No-change detection now uses a separate read-only AST fingerprint, excluding package-version and generated diagnostic stamps while retaining model/method definitions and dependency/runtime requirements. Exact source hashes still bind approval and artifacts. Older releases without the semantic fingerprint conservatively require review once.
