# Releasing GUIDE

A release is a version bump on `main`, a tag, and a published GitHub release with four assets. The Claude directory listing tracks `main`, so every push to `main` creates a directory version to review: batch changes, and merge once.

## 1. Bump the version

`GUIDE_VERSION` in `skill/build_skill.py` is the authority. Change it, then change every site `python check_versions.py` names until it prints "All ... version sites say X.Y.Z".

- `CITATION.cff`: `version` and `date-released`.
- `README.md`: the "Latest" line (version, date, one sentence on what changed).
- `CHANGELOG.md`: move the Unreleased entries under `## [X.Y.Z] - YYYY-MM-DD` and add the compare link at the foot.
- `skill/guide-instructional-design/package.json`: keep it to the plain npm fields it has. The directory refuses a plugin whose `package.json` carries custom fields.
- `plugin.json`: `repository` stays a string.

Done when `python check_versions.py` passes.

## 2. Regenerate

```
python skill/build_skill.py
python docs/build_rubric_docx.py
```

The second needs `python-docx`, and Word on Windows for the table of contents page numbers.

Done when `git status` shows only intended changes and `python docs/build_rubric_docx.py --check` prints "Printable rubric is current."

## 3. Check

Run every step of `.github/workflows/checks.yml` locally, then `claude plugin validate skill/guide-instructional-design-plugin` and `claude plugin validate .`.

Done when all pass. A manifest error surfaces only as "Failed to install plugin" in the app, so validate here.

## 4. Merge

Open a pull request, wait for the `offline` check on the last commit, and merge. Confirm the last commit you pushed is the pull request's head before merging: a fix pushed after the merge is not in the release.

Done when `main` shows the new version in `plugin.json` and its check run is green.

## 5. Build the assets from the merged commit

```
git -c core.autocrlf=false archive --format=zip -o guide-instructional-design.plugin <commit>:skill/guide-instructional-design-plugin
git -c core.autocrlf=false archive --format=zip --prefix=guide-instructional-design/ -o guide-instructional-design.skill <commit>:skill/guide-instructional-design
```

The `.plugin` has the plugin's contents at the archive root. The `.skill` has one top-level folder, `guide-instructional-design/`. Both use forward slashes. Take `GUIDE_Rubric_Document.docx` and `Installing-GUIDE-in-Claude.pdf` from the same commit.

Done when both archives open, each states the new version (`.claude-plugin/plugin.json`, `guide-instructional-design/package.json`), and the plugin has one file per agent.

## 6. Tag and publish

```
git tag -a vX.Y.Z <commit> -m "GUIDE vX.Y.Z"
git push origin refs/tags/vX.Y.Z
gh release create vX.Y.Z --verify-tag --latest --title "GUIDE vX.Y.Z" --notes-file notes.md <four assets>
```

Release notes: one sentence on the release, a Highlights list, "The full list follows.", then the version's changelog section. State what was not verified.

Done when `gh api repos/<owner>/<repo>/releases/latest --jq .tag_name` prints the new tag and all four assets show as uploaded.

## 7. After publishing

- **README badge.** GitHub caches the release badge. Find the badge's `camo.githubusercontent.com` URL in the rendered repository page and send it `curl -X PURGE <url>`.
- **Zenodo.** Publishing the release archives it and mints a version DOI. The concept DOI in `CITATION.cff` and the README covers every version, so no DOI edit is needed. A record can sit at "Received" for a while; leave it, because re-creating a release risks a duplicate record.
- **Claude directory.** The listing owner selects Publish in the directory portal for the new version.
- **Self-evaluation.** Score the release against the rubrics before the tag when it changes a rubric, so what the evaluation finds can be fixed in the release.
