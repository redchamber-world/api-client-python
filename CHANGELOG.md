# Changelog

Every version of the RedChamber World API client libraries. The three libraries — Python,
JavaScript / TypeScript, Go — are released together and carry one version number.

## 1.1.0

- A call returns typed data: the library's own models (Python), interfaces (JavaScript /
  TypeScript) and structs (Go) in the place of plain data. A call of an operation that answers
  with no body returns nothing.
- In the Python library a time, a day and an id are what they are: a field or an argument the
  API describes as a date-time, a date or a UUID is a `datetime`, a `date` or a `UUID`.
- A refused request says why. Its error carries the API's own sentence, the answer's status code
  and, when the API names one, its error code — and, whatever the refusal, the seconds to wait
  when the answer says them and the answer's body as data. A request the API could not read
  gives a `ValidationError` that lists each field's fault; a rate limit gives a
  `RateLimitError`; a missing or invalid key gives an `AuthenticationError`. Each of the three
  is a `RedChamberError`, which every other refusal gives.
- An answer that is not what this version of the library expects gives a `RedChamberError`
  that says so (Python, Go).
- The JavaScript and the TypeScript library are one package, `@redchamber_world/api-client`:
  written in TypeScript and compiled to JavaScript with its types.
- Each library's manifest is made for its registry: the Python package for PyPI (`pyproject.toml`,
  with the marker that tells a type checker the package is typed), the npm package (it holds the
  compiled library), the Go module (`go.mod` as `go mod tidy` writes it, the sources as `gofmt`
  writes them). The README says how this version is installed.
- The error `NotFoundError` is gone: no call gave one.

## 1.0.0

- The libraries as the developer portal handed them out as ZIP files.
