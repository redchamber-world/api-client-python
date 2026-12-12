# RedChamber World API client for Python

The official RedChamber World API client for Python: the package `redchamber-world-api-client`, imported as `redchamber_world_api_client`.

## Installation

This library is on PyPI:

```bash
pip install redchamber-world-api-client
```

## Quick Start

```python
import os

from redchamber_world_api_client import RedChamberClient

client = RedChamberClient(api_key=os.environ["REDCHAMBER_API_KEY"])

# List your worlds
list_worlds = client.worlds.list_worlds()
print(list_worlds)

# Search public worlds
search_worlds = client.worlds.search_worlds(q="example")
print(search_worlds)

# List your store sales
list_sales = client.store.list_sales()
print(list_sales)
```

A call returns one of the models of `redchamber_world_api_client/models.py`, built from the API's answer. A call that sends a body takes it as one of those models; a field left unset (`None`) is not sent.

## Authentication

Every call needs an API key: create one in the [developer portal](https://redchamber.world/developer). The client sends it in
the `X-API-Key` header; the samples read it from the environment variable `REDCHAMBER_API_KEY`.
Each call needs one of the key's scopes. The library's groups, as the API's description words them:

- `client.worlds` — Your worlds, and public world search (worlds:read)
- `client.assets` — Your asset library (content:read)
- `client.store` — Your store listings (content:read) and sales (analytics:read)
- `client.projects` — Import, check and publish your projects, and follow their releases (projects:write). Every call of the group needs that scope — reading a job, a check or the releases too — and the key's owner must have verified their e-mail address and age; a test key never holds it, so it is served to live keys only. The key acts as its owner: it imports new projects as theirs and publishes their own, reads and checks every project they work on, and pulls, updates from a ZIP file, sends to the review and makes live where their role in the project allows.

## Error Handling

A call the API refuses gives one of the library's errors. Each is a `RedChamberError` and carries
the API's own sentence, the answer's status code and — when the API names one — its error code:
`AuthenticationError` (401), `RateLimitError` (429), `ValidationError` (422, with each field's
fault), and `RedChamberError` itself for every other refusal.

Every error also has `retry_after` — the seconds the answer's `Retry-After` header says to wait, or `None` — and `body`, the answer's JSON body as data, or `None`: every fact the API sends with a refusal is read from it.

```python
import os

from redchamber_world_api_client import (
    AuthenticationError,
    RateLimitError,
    RedChamberClient,
    RedChamberError,
    ValidationError,
)

client = RedChamberClient(api_key=os.environ["REDCHAMBER_API_KEY"])

try:
    result = client.worlds.list_worlds()
    print(result)
except AuthenticationError:
    print("Invalid API key")
except RateLimitError as error:
    print(f"Rate limited: {error}")
except ValidationError as error:
    for fault in error.errors:
        print(f"{fault['field']}: {fault['message']}")
except RedChamberError as error:
    print(f"Refused ({error.status_code}): {error}")
```

An answer that is not what this version of the library expects raises a `RedChamberError` that says so, with what did not fit as its cause.

## Documentation

The API's documentation: [https://redchamber.world/developer/documentation](https://redchamber.world/developer/documentation)

## License

RedChamber World API Client License — see the LICENSE file.
