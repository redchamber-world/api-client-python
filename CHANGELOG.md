# Changelog

Every version of the RedChamber World API client libraries. The three libraries — Python,
JavaScript / TypeScript, Go — are released together and carry one version number.

## 1.2.0

- A new group of calls, `projects`, acts on your projects with a key that holds the scope
  `projects:write`: upload a ZIP file, import it or a GitHub repository as a new project, check
  either before it is imported, bring a GitHub repository's new changes into its project, bring
  an uploaded ZIP file into a project as a new version of its files (`update_from_zip`: merged
  with what was changed in Creator Studio, or in place of the project's files), check a
  project, publish a release of it, list its releases and read one, send a release to the
  review and make an approved one go live. An upload for an update names the project it will
  update (`start_upload`'s `project_id`): its size is then held to the plan of that project's
  owner, and an upload for an archived project is refused, as its update would be. A project
  that follows a GitHub repository takes a ZIP file too: its pulls and its ZIP files are two
  lines of copies merged into the same project. The same rules and the same review apply as in
  Creator Studio. The key acts as you: it publishes the projects you own, reads and checks every
  project you work on, and pulls, updates from a ZIP file, sends to the review and makes live
  where your role in the project allows.
- A call that sends a body takes it as the library's own type of it: a model (Python), an
  interface (JavaScript / TypeScript), a struct (Go). A field you may leave out is left out when
  you do not set it; in Go such a field is a pointer, so a `false`, `0` or `""` you set is sent.
- An import, a check before an import, a pull and an update from a ZIP file run as jobs: their
  call returns the job's id at once, and `get_job` returns the job until it is done or failed.
  An upload not completed or another job of yours running fails the job, and so does a file
  over a limit of your plan — a check lists it among its findings instead. A job that fails
  `job_running` names in its error the import, check or update of yours that runs
  (`running_job_id`), to read with `get_job`; it is null when that job has no id to read.
- A refused call of the `projects` group names the platform's rule (`rule`). A check's findings
  carry the line and the data of what they found, and a release carries the scan of its files —
  each finding with its rule, its file and its line.
- Every call of the `projects` group needs `projects:write` — reading a job, a check or the
  releases too — and the key's owner to have verified their e-mail address and their age. A test
  key cannot hold `projects:write`: use a live key.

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
