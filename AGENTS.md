# For coding agents

This repository is on by default in Homebrew, on head units of real cars. Before you open or update a pull request here, run the
same checks as CI, and give the app values that no other app has.

## Run the checks

From the top of the repository. `repo-tool.py` goes outside it: do not commit it.

```sh
git fetch https://github.com/aaayd/SPAppstore-Repo main:refs/remotes/store/main beta:refs/remotes/store/beta
curl -fsSLo ../repo-tool.py https://raw.githubusercontent.com/aaayd/SPAppstore-SampleRepo/main/repo-tool.py

python3 ../repo-tool.py check .
python3 tools/check-conflicts.py --also store/main --also store/beta --repo-tool ../repo-tool.py
python3 -m unittest discover -s tools        # if you changed something in tools/
```

`--verbose` shows what the checker found in each app: the values that are taken. Look at the open pull requests as well: it does not
know them.

## Deconflict

An app made from a copy of another one still has that one's values. Give it its own:

- `PackageID` from `0x50` to `0xFF`, not `0xC1` (Homebrew). `repo-tool.py add` **replaces** the app that has the ID, whoever made it,
  so look before you add. An app that is out keeps its ID
- name, and names of its programs
- `PartNumber`: 8 digits and 2 capital letters, such as the `PackageID` as a decimal number: `0xDF` is 223, so `49000223AA`
- port on `127.0.0.1`, not `47110` (Homebrew)
- names of shared memory, mutexes and events
- a new random GUID for its firewall sublayer
- folders: `\HDD3\homebrew\<App>`, `\HDD3\homebrew\logs\<App>`, and its files in `\Temp`
- icons that are square, with 14 of 84 pixels clear on every side

Change these in the app's source, build it again and add the new package. Do not edit a package or `spappstore.json` by hand.

## Rules

- Fix every error. Do not get rid of one by changing the checker, its list of exceptions, the workflow or somebody else's app. If
  the checker is wrong, say so in the pull request.
- Look at the warnings, and name those about your app in the pull request.
- Names and paths that the app puts together while it runs are not seen. Search the source for them yourself.
- Say truthfully what was tried in a car, on which IHU version, and what only on a computer.
- After opening the pull request, look whether its checks passed.
