<!-- Title: the app, its version and what is new, such as "Fuel 0.1.4: diesel too". Delete what does not fit. -->

## What is new

<!-- For a new app: what it does, for whom, and a link to its source. -->

## Tried

<!-- Be exact: nobody minds "not in a car yet", but people need to know. -->

- In a car: <!-- which car, which IHU version, what you did; or "not yet" -->
- Only on a computer:

## Before you send it

- [ ] `repo-tool.py check` and `tools/check-conflicts.py` pass ([how](https://github.com/aaayd/SPAppstore-Repo/blob/main/AGENTS.md#run-the-checks)). Warnings about this app are explained above
- [ ] The app has values of its own: `PackageID`, part number, names, folders, port ([which](https://github.com/aaayd/SPAppstore-Repo/blob/main/AGENTS.md#deconflict)), and no other open pull request uses the same `PackageID`
- [ ] `ihu` names only versions that it is built for
- [ ] The row in the README is short and has the source and the licence. What is new goes into `pages/<PackageID>/CHANGELOG.md`, and `page` and `changes` are still in `spappstore.json`
- [ ] I made this app, or its licence lets me pass it on
