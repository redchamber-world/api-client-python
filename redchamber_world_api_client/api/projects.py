"""API: projects"""

from typing import Optional
from uuid import UUID

from ..models import PublicCheck, PublicGithubImport, PublicJob, PublicJobStarted, PublicPublish, PublicPublished, PublicRelease, PublicReleaseList, PublicUpload, PublicUploadStart, PublicZipImport, PublicZipUpdate


class ProjectsAPI:
    """API endpoints for projects"""

    def __init__(self, client):
        self._client = client

    def start_upload(self, data: PublicUploadStart) -> PublicUpload:
        """
        Start an upload of a ZIP file

        The addresses to PUT a ZIP file's parts to, to import it, to check it or to bring it into
a project: one signed address of the platform's storage for each part, which takes that part
for an hour. The file must be within your plan's size for an import (`too_large`
otherwise) — or, for a file that will update a project (`update_from_zip`), within the plan
of that project's owner: give the project's id (`project_id`), and your role in the project
must let you change it. With `project_id` the start is refused as a call on that project
is — `not_allowed`, `not_found`, `already_running` while the project is being copied — and,
for an archived project, as its update would be, so no file is uploaded for an update that
cannot happen: `refused_by_rule` with `rule` `project_archived` (unarchive it in Creator
Studio first). PUT every part, keep each part's `ETag`, then hand the upload to
`import_zip`, `check_zip` or `update_from_zip`. An upload nothing used is removed a day
after it started. After a 503, ask again.
        """
        path = "/api/v1/public/projects/uploads"
        answer = self._client._request(
            method="POST",
            path=path,
            params=None,
            json=data.model_dump(mode="json", exclude_none=True),
        )
        return self._client._model(answer, PublicUpload)

    def import_zip(self, data: PublicZipImport) -> PublicJobStarted:
        """
        Import an uploaded ZIP file as a new project

        Start the import of an uploaded ZIP file as a new project, as Creator Studio's import
does: the same limits of your plan (its size, its files), one import, check or update of
yours at a time. Answers the job's id at once, before the upload is completed and the file
is read:
what the import refuses of the upload or the file — `upload_incomplete`, `too_large`,
`too_many_files`, `not_a_project`, `manifest_invalid` … — is the job's failure, its
`error.code`. Read the job until it is `done` — its `project` is the project the import
made — or `failed`. A file whose `redchamber.json` is missing gets settings the platform
drafts: confirm them once in Creator Studio before you publish. An import that has completed
the upload removes it when it ends.

A 503 may come after the import started; one that started goes on, and its project appears
in Creator Studio: look there first, then start again with the same upload. While that
import runs its upload stays, and the new job fails `job_running` with
`error.running_job_id` naming the running import: read that job. If it ended after
completing the upload, the upload went with it: the new job fails `upload_incomplete`. A
job that fails `job_running` because a job of yours reads another upload, or a GitHub
repository, loses its own upload: upload the file again when that job has ended.
        """
        path = "/api/v1/public/projects/imports/zip"
        answer = self._client._request(
            method="POST",
            path=path,
            params=None,
            json=data.model_dump(mode="json", exclude_none=True),
        )
        return self._client._model(answer, PublicJobStarted)

    def import_github(self, data: PublicGithubImport) -> PublicJobStarted:
        """
        Import a GitHub repository as a new project

        Start the import of a GitHub repository as a new project, as Creator Studio's import
does: the same limits of your plan, one import, check or update of yours at a time, at most
10 imports of a GitHub repository an hour — the ones you start in Creator Studio among them.
Answers the job's id at once; read the job until it is `done` — its `project` is the
project the import made — or `failed`. A repository whose `redchamber.json` is missing gets
settings the platform drafts: confirm them once in Creator Studio before you publish.

A 503 may come after the import started, and every import makes a new project: look for
the project in Creator Studio before you ask again. Asked again while that import runs,
the answer is a job that fails `job_running`, its `error.running_job_id` naming the running
import: read that job.
        """
        path = "/api/v1/public/projects/imports/github"
        answer = self._client._request(
            method="POST",
            path=path,
            params=None,
            json=data.model_dump(mode="json", exclude_none=True),
        )
        return self._client._model(answer, PublicJobStarted)

    def check_zip(self, data: PublicZipImport) -> PublicJobStarted:
        """
        Check an uploaded ZIP file before it is imported

        Start the check of an uploaded ZIP file: what a publish of it would refuse that its files
already tell, with nothing imported. One import, check or update of yours at a time.
Answers the job's id at once, before the upload is completed: an upload that is not complete
fails the job (`upload_incomplete`), and a file the import would refuse — too large, too
many files, no project — is one of the check's findings. Read the job until it is `done` —
its `check` holds the findings — or `failed`. A check that has completed the upload removes
it when it ends: upload the file again to import it.

A check changes nothing: after a 503, start it again with the same upload. While the first
check runs its upload stays, and the new job fails `job_running` with
`error.running_job_id` naming the running check: read that job. If it ended after
completing the upload, the upload went with it: the new job fails `upload_incomplete`. A
job that fails `job_running` because a job of yours reads another upload, or a GitHub
repository, loses its own upload: upload the file again when that job has ended.
        """
        path = "/api/v1/public/projects/checks/zip"
        answer = self._client._request(
            method="POST",
            path=path,
            params=None,
            json=data.model_dump(mode="json", exclude_none=True),
        )
        return self._client._model(answer, PublicJobStarted)

    def check_github(self, data: PublicGithubImport) -> PublicJobStarted:
        """
        Check a GitHub repository before it is imported

        Start the check of a GitHub repository: what a publish of it would refuse that its files
already tell, with nothing imported. One import, check or update of yours at a time, at
most 10 checks of a GitHub repository an hour — the ones you start in Creator Studio among them.
Answers the job's id at once; read the job until it is `done` — its `check` holds the
findings — or `failed`. A check changes nothing: after a 503, ask again (a job that fails
`job_running` means an import, check or update of yours still runs: its
`error.running_job_id`
names it when it has an id — read that job, or wait, then ask again).
        """
        path = "/api/v1/public/projects/checks/github"
        answer = self._client._request(
            method="POST",
            path=path,
            params=None,
            json=data.model_dump(mode="json", exclude_none=True),
        )
        return self._client._model(answer, PublicJobStarted)

    def get_job(self, job_id: UUID) -> PublicJob:
        """
        Read a job

        One of your jobs — an import, a check before an import, a pull, an update from a ZIP
file — by the id its start answered: `running`, then `done` with its outcome or `failed`
with why. A job is kept for 24 hours after it ends. Like every operation of the group, it
needs `projects:write`.
        """
        path = f"/api/v1/public/projects/jobs/{self._client._text(job_id)}"
        answer = self._client._request(
            method="GET",
            path=path,
            params=None,
            json=None,
        )
        return self._client._model(answer, PublicJob)

    def pull_project(self, project_id: UUID) -> PublicJobStarted:
        """
        Bring GitHub's new changes into a project

        Start a pull of the GitHub repository a project follows: its new changes are merged into
the project, as Creator Studio's pull does — at most 30 pulls of a project an hour, the ones
you start in Creator Studio among them; your role in the project must let you change it.
Answers the job's id at once; read the job until it is `done` — its `pull` says what it
brought in — or `failed`. A change that conflicts with one made on the platform fails the
job (`merge_conflict`): resolve it in Creator Studio. The pull acts on what the project
follows when its job starts: a project made to follow another repository — or another branch
or folder of the same one — since your call fails the job `link_changed`, nothing read and
nothing written — pull once more, and it pulls from what the project follows now; one that
follows no repository any more fails it `not_github_project`. After a 503, ask again: a job that fails `job_running` means
the first pull still runs; once it has ended, a second pull brings in only what is new
(`up_to_date` when nothing is).
        """
        path = f"/api/v1/public/projects/{self._client._text(project_id)}/pull"
        answer = self._client._request(
            method="POST",
            path=path,
            params=None,
            json=None,
        )
        return self._client._model(answer, PublicJobStarted)

    def update_from_zip(self, project_id: UUID, data: PublicZipUpdate) -> PublicJobStarted:
        """
        Bring an uploaded ZIP file into a project

        Start the update of a project from an uploaded ZIP file — a new version of its files —
as Creator Studio's "Update a project" does: the limits of the plan of the project's owner
(the file's size, its files), one import, check or update of yours at a time, and your role
in the project must let you change it. Start the upload with the project's id
(`start_upload`'s `project_id`), so the file's size is held to that plan from the start.
Answers the job's id at once, before the upload is completed and the file is read: what the
update refuses of the upload or the file — `upload_incomplete`, `too_large`,
`too_many_files`, `not_a_project` … — is the job's failure, its `error.code`. Read the job
until it is `done` — its `update` says what it did — or `failed`. Nothing is published:
publish the project when you are ready.

`merge`, the default, brings in what the file changes since the copy brought in before,
and keeps what was changed in Creator Studio. A file changed both in the ZIP file and in
Creator Studio fails the job (`merge_conflict`): resolve it in Creator Studio. A project
that holds no copy brought in from a ZIP file before — one made in Creator Studio or
imported from a GitHub repository, for one — has nothing to merge with: a merge is
refused `refused_by_rule` with `rule` `no_earlier_copy`; replace its files once, and the
updates after it can merge. `replace` makes the project's files the
file's and keeps the project as it was on a backup branch (the job's
`update.backup_branch`); a file that holds no `redchamber.json` gets settings the platform
drafts again (the job's `update.settings_drafted`): confirm them once in Creator Studio
before you publish. A project that follows a GitHub repository takes a ZIP file too: its
pulls (`pull_project`) and its ZIP files are two lines of copies, each merged into the same
project — a ZIP file merges with the ZIP file brought in before it, never with the
repository's copy. An archived project is not updated: refused `refused_by_rule` with `rule`
`project_archived` — unarchive it in Creator Studio first. The job reads both rules again
before it writes anything: a project archived after the update started fails the job
`project_archived`, and a merge into one that has no earlier copy by then fails it
`no_earlier_copy`.

What becomes of the upload. A start refused before its job exists — `refused_by_rule`
(`no_earlier_copy`, `project_archived`), `not_allowed`, `not_found`, `already_running` —
leaves the upload where it is: start again with the same upload once
the project allows it. Once the job exists, it removes the upload whatever it ends with — it
ran, its first step was refused (its `error.code`: the upload or the file, or the platform
unable to read the plan of the project's owner), or the rules read again refused it — but
when it fails `job_running`, it is the job that runs which decides. A job that fails
`job_running` naming a job of yours that reads this same upload — the update or the check
you started with it — leaves the upload to that job, which removes it when it ends: read
that job with `get_job`, and do not start again with this upload. A job that fails
`job_running` because of any other job — another job of the project (a pull, a reset,
resolving its conflicts, linking it to a GitHub repository, or an update another of its
members started; no `error.running_job_id`), another job of yours that reads another upload
or a GitHub repository, or a job of yours started in Creator Studio, which has no id —
loses its own upload: upload the file again when that job has ended. Rarely the platform
cannot tell what your running job reads: the job then fails `job_running` naming none and
the upload is left where it is — your own running update may be reading it, or nothing is,
and a program cannot tell which. Do not upload the file again: start again with the same
upload once that job has ended — the start then runs, or it fails `upload_incomplete`: the
upload is gone, so the job that ran was your own update of it — read how that job ended
(`get_job`, with the id its start answered) before you send the file once more, since a
replace sent again is made again. A job that fails `unavailable` met a platform that could not answer: when it could not take the
lock that guards the upload, the upload stays where it is; when it could not read the plan
of the project's owner, the upload went. It went too when the platform could not hold the
project or read its branches. Start again with the same upload in a moment — a job that
then fails `upload_incomplete` says it went: upload the file again. An upload nothing used
is removed a day after it started.

A 503 may come after the update started, and one that started goes on. Find out whether it
did before you upload the file again — above all for `replace`, which a second upload would
make once more. Starting again with the same upload finds out without repeating anything:
while the first runs, the new job fails `job_running` naming it — read that job with
`get_job`: it holds the upload and says what it did; once the first has ended its upload
went with it, so the new job fails `upload_incomplete` and nothing runs twice; and when no
update had started, the new one runs. A start whose answer was lost has no id to read, so
after `upload_incomplete` only Creator Studio shows whether that update ran (the project's
history): look there, and upload the file again only if it did not. A merge of a copy the
project already holds changes nothing (`up_to_date`).
        """
        path = f"/api/v1/public/projects/{self._client._text(project_id)}/imports/zip"
        answer = self._client._request(
            method="POST",
            path=path,
            params=None,
            json=data.model_dump(mode="json", exclude_none=True),
        )
        return self._client._model(answer, PublicJobStarted)

    def check_project(self, project_id: UUID, ref: Optional[str] = None) -> PublicCheck:
        """
        Check a project

        What a publish of the project would refuse that its files already tell — the rules
Creator Studio's Check runs, each finding with its rule's code — and what will not work as
you expect. Nothing is changed. Any project you work on can be checked, one check of yours
at a time on each, at most 30 checks an hour — the ones you run in Creator Studio among
them.
        """
        path = f"/api/v1/public/projects/{self._client._text(project_id)}/check"
        answer = self._client._request(
            method="GET",
            path=path,
            params={"ref": ref},
            json=None,
        )
        return self._client._model(answer, PublicCheck)

    def publish_release(self, project_id: UUID, data: PublicPublish) -> PublicPublished:
        """
        Publish a release of a project

        Publish a release of a project you own, as Creator Studio's Publish does: the same
rules — the project's check, your declaration, the builds a day of your plan — and the same
review. Only its owner publishes a project: one you work on with others is answered
`not_found`, as a project you cannot reach is. The release answers `building`; read it
until it is reviewed: once approved it goes live, or waits `ready` for your go-live
(`preview_before_going_live`).

A publish the project's check refuses answers `refused_by_rule` naming the rule
(`RELEASE_CHECK_FAILED`); what it found — each finding with its file and line — is the
check's to say (`check_project`). A release the scan of its files refuses fails
`scan_rejected`: its findings are the release's `scan`.

The page a release makes — its name, its description, its tags — has limits of its own,
refused `refused_by_rule` with the rule that names which. Its name is the listing title of
the project's `redchamber.json` or, when that title is blank, the project's own name: 255
characters at the longest (`world_name_too_long`) — a listing title is always shorter, so
the name refused is the project's own: give the listing a title in the files you bring in,
or shorten the project's name in Creator Studio. Its description and its tags are the
project's own, which this API does not change: a description of 2000 characters at the
longest (`world_description_too_long`) and 10 tags or fewer (`world_too_many_tags`) —
shorten the description or remove tags in the project's settings in Creator Studio, then
publish again.

A program publishes a project whose repository carries its own `redchamber.json`. A
project whose settings the platform drafted — when it was imported, or again when an update
replaced its files — must have them confirmed once in Creator Studio
(`settings_unconfirmed` until then). What a release sells is set in
the project's `redchamber.plan.json`, never in this request. A 503 may come after the
release was made: list the project's releases before you publish again.
        """
        path = f"/api/v1/public/projects/{self._client._text(project_id)}/releases"
        answer = self._client._request(
            method="POST",
            path=path,
            params=None,
            json=data.model_dump(mode="json", exclude_none=True),
        )
        return self._client._model(answer, PublicPublished)

    def list_releases(self, project_id: UUID) -> PublicReleaseList:
        """
        List a project's releases

        A project's releases, newest first, and the one players play now — of any project you
work on.
        """
        path = f"/api/v1/public/projects/{self._client._text(project_id)}/releases"
        answer = self._client._request(
            method="GET",
            path=path,
            params=None,
            json=None,
        )
        return self._client._model(answer, PublicReleaseList)

    def get_release(self, project_id: UUID, release_id: UUID) -> PublicRelease:
        """
        Read a release

        One release of a project: its state, its build and its review.
        """
        path = f"/api/v1/public/projects/{self._client._text(project_id)}/releases/{self._client._text(release_id)}"
        answer = self._client._request(
            method="GET",
            path=path,
            params=None,
            json=None,
        )
        return self._client._model(answer, PublicRelease)

    def submit_release(self, project_id: UUID, release_id: UUID) -> PublicRelease:
        """
        Send a release to the review

        Send a release that waits `built` (its publish held it before the review) to the
review — your role in the project must let you change it. Answers the release as the send
left it. After a 503, read the release: it may already be in `review`.
        """
        path = f"/api/v1/public/projects/{self._client._text(project_id)}/releases/{self._client._text(release_id)}/submit"
        answer = self._client._request(
            method="POST",
            path=path,
            params=None,
            json=None,
        )
        return self._client._model(answer, PublicRelease)

    def go_live(self, project_id: UUID, release_id: UUID) -> PublicRelease:
        """
        Make an approved release go live

        Make a release that waits `ready` (approved; its publish asked to preview it first) go
live: players play it from now on — your role in the project must let you change it.
Answers the release, `published`. After a 503, read the release: it may already be
`published`.
        """
        path = f"/api/v1/public/projects/{self._client._text(project_id)}/releases/{self._client._text(release_id)}/go-live"
        answer = self._client._request(
            method="POST",
            path=path,
            params=None,
            json=None,
        )
        return self._client._model(answer, PublicRelease)

