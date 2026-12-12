# OpenPlexApi Python SDK

Generated Python client for the OpenPlex API. The released package is `openplexapi` 0.2.0, compatible with spec 0.3.2. SDK and spec versions are independent; see the [SDK list](https://github.com/OpenPlexApi/OpenPlexApi.Specification#sdks) for package versions.

Browse the [OpenPlex API reference](https://openplexapi.github.io/OpenPlexApi.Specification/docs/) for endpoints, authentication requirements, and response schemas.

## Install

```sh
python -m pip install openplexapi
```

Python 3.11 or newer is required.

## Use

Each API service has its own client class. Set a PMS base URL on the PMS client's `Configuration`; use a separate client for Plex-hosted APIs and configure authentication only where the operation requires it. Do not share token-bearing configurations between services.

```python
from openplexapi import ApiClient, Configuration, GeneralApi

pms = Configuration(host="http://localhost:32400")
pms_api = GeneralApi(ApiClient(pms))
identity = pms_api.get_identity()
print(identity)
```

The generated package also exports service clients, models, `ApiClient`, `ApiResponse`, and API exceptions from `openplexapi`. Operation names, parameters, authentication requirements, and response types come from the [OpenPlex API specification](https://github.com/OpenPlexApi/OpenPlexApi.Specification).

## Scope and limitations

The package exposes generated HTTP API clients. It does not provide a custom high-level Plex facade. XML and WebSocket upgrade handling are not implemented as custom SDK features; check each operation's supported response media types and transport behavior before relying on them. Authentication credentials must be configured for the service and operation you call.

## Releases

The [PyPI release history](https://pypi.org/project/openplexapi/#history) lists published package versions. The [specification repository](https://github.com/OpenPlexApi/OpenPlexApi.Specification#sdks) links all SDKs; package and spec versions do not advance together.

Release candidates are generated from a published, checksum-verified spec tag and freeze the generated source and wheel with provenance and checksums. The publication workflow accepts a specific successful candidate run and source commit, verifies artifact hashes, then publishes that frozen wheel to PyPI. It uses GitHub Trusted Publishing with OIDC; PyPI credentials are not stored as repository secrets. Cross-repository dispatch and reporting use a separate fine-grained `RELEASE_TOKEN`. Do not rebuild after approving a candidate: make and review a new candidate if any input or artifact changes.

## Development

The release workflow installs build/test tooling, builds and installs the wheel, imports `openplexapi`, and runs the focused client tests. Candidate compatibility review and the release workflow are separate steps. See [candidate workflow](https://github.com/OpenPlexApi/OpenPlexApi.Python.SDK/blob/master/.github/workflows/candidate.yml) and [publish workflow](https://github.com/OpenPlexApi/OpenPlexApi.Python.SDK/blob/master/.github/workflows/publish.yml).
