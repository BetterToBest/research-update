# Upload prompt (Duke pastes this into an old session only if the session declined a message from Claude)

Fill in the three `<...>` values from Claude's survey result. Never paste a token: the environment's proxy authenticates zenodo.org.

```
The repo compassionism-sim-results was disabled by GitHub. Do not fetch from or push to it, and do not publish anything.
Upload these folders from the clone on this machine into the existing NEW-VERSION DRAFT <DRAFT_ID> of the published Zenodo record 24615619 (do not create a deposition, do not publish): <FOLDER LIST, one per line, with where each is: checked out, or only in git objects>.
For a folder only in git objects: `GIT_NO_LAZY_FETCH=1 git -C <clone> archive origin/main <folder> | tar -x -C /tmp/recovered` (stop and tell me if blobs are missing; do not fetch).
For each folder, smallest first:
 1. `cd` to its parent, run `sha256sum -c <folder>/SHA256SUMS` (it must pass; if it does not, skip the folder and report which files failed).
 2. `tar -czf /tmp/up/<folder>.tar.gz <folder>`; record `sha256sum` and `md5sum` of the tarball.
 3. Skip it if the draft or the published record already lists that file name:
    `curl -sS https://zenodo.org/api/deposit/depositions/<DRAFT_ID>` (field `files`).
 4. Upload: BUCKET from the same JSON (`links.bucket`), then
    `curl -sS -L --retry 3 --upload-file /tmp/up/<folder>.tar.gz "$BUCKET/<folder>.tar.gz"`; the reply's `checksum` must equal the md5 you recorded.
Write /tmp/up/SHA256SUMS-<this session's UTC date and time>.txt with the sha256 of every tarball and upload it the same way.
No token is needed. If Zenodo answers 401 or 403, stop and say so: do not ask me for a token.
Report: each folder with its tarball size, SHA-256 and whether the check and upload passed, and anything that failed.
```
