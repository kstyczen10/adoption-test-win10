# Making a release

How a version of this repository is released. It is done by hand on purpose: there is no release automation. A release is a version number,
a changelog section, a Git tag and a GitHub release. No package and no container image is published.

**Approvals:** every commit, push and pull request, the tag, the push of the tag and the draft release each need their own "yes" from the
owner. **Only the owner merges, and only the owner publishes the release.**

The **release commit** is the commit on `main` that the merge of the release pull request creates. Everything below refers to its full
commit ID, never to `main` or `HEAD`, because `main` can advance in the meantime.

## 1. Before the release

- CI on `main` is green, and no pull request for this version is open.
- The acceptance criteria of the version are met; for v1.0.0 they are in the [roadmap](roadmap.md).
- Every manual scenario has a result that allows the release ([verification.md](verification.md)). `ACCEPTED LIMIT` needs the owner's
  individual decision and a reason.

## 2. Release pull request

1. Create a branch, for example `chore/release-1.2.0`.
2. Change `__version__` in `src/acme_notes/__init__.py`. This is the only place. Then refresh the installed package:

   ```shell
   uv sync --locked --reinstall-package acme-notes
   ```

   Without `--reinstall-package`, uv keeps the old version in the environment, and `tests/test_smoke.py` fails.
3. Prepare the changelog manually and add it to [CHANGELOG.md](../CHANGELOG.md).
4. Review the changelog for accuracy and unwanted content.
5. Confirm the planned publication date in UTC.
6. Update the statements about versions in `README.md` and `SECURITY.md`, run the full gate, and open the pull request.


## 3. Identify and check the release commit

After the owner has merged the release pull request:

```shell
gh pr view <number> --json headRefOid,mergeCommit
git fetch origin
git diff --quiet <reviewed head> <release commit>
gh run list --commit <release commit>
```

- `git diff` must end with exit code 0: the release commit has exactly the reviewed content. Otherwise another change was merged in
  between; stop and review the difference.
- The CI run of the release commit itself must have passed with every required check. CI does not run for tags. If a later push to `main`
  cancelled the run, start it again for this commit; a run of a later commit is no evidence.

## 4. Tag

```shell
git tag -a v1.2.0 <release commit> -m "v1.2.0"
git rev-parse "v1.2.0^{commit}"
git push origin v1.2.0
```

Compare the output of the second command with the release commit before the push. Push only this tag, never `--tags`. The tag is annotated
and not signed, because signing needs Git configuration that agents may not change.

## 5. GitHub release

1. The owner switches on "immutable releases" in the repository settings before the first release. The tag and the files of a published
   release can then not be changed.
2. Create a draft. The notes file holds the changelog section and the known limits:

   ```shell
   gh release create v1.2.0 --verify-tag --draft --title "v1.2.0" --notes-file <file>
   ```

3. The owner reads the rendered draft: no unwanted mention, link or image. Then the owner publishes it on GitHub.

## 6. After publishing

- `git ls-remote origin "refs/tags/v1.2.0^{}"` shows the release commit, also if `main` has advanced.
- The release is marked as "Latest", and the quick start works in a fresh clone of the tag.
- Record the release commit, the CI run, the tag and the release in the milestone report, in a pull request of its own.

## If the publication date changes

The date in `CHANGELOG.md` is part of the release commit. If the release is published on another day, what to do depends on how far it is:

| State | What to do |
|---|---|
| Release pull request not merged | Correct the date in it |
| Merged, tag not pushed | Correct only the date in a new, reviewed pull request. Its merge commit is the **new release commit**: repeat section 3 with it. If a local tag exists, the owner removes it first |
| Tag pushed, not published | Do not move the tag and do not change the date in the tagged version. Publish that commit, and write the actual date and the reason into the release notes and the milestone report |
| Published | Change nothing in the tag or the release. GitHub shows the actual date of publishing |

In the last two cases a later pull request may add a note to the section in `CHANGELOG.md` on `main`. It does not become part of the release.

In the second case, `main` may already contain other changes. They would then be released too, so review them, and add them to the section if they
belong there. If they must not be released, stop; the owner decides.

## If something is wrong

| When | What to do |
|---|---|
| Before the tag is pushed | The owner removes the local tag; correct and start again at step 3 |
| Tag pushed, release still a draft | Stop. The owner decides; agents do not delete or move tags |
| Release published | Never move the tag. Release a new patch version and say what was wrong |
