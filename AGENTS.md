# Working on Control My Browser

Read [the overview](README.md) and [how it works](docs/design.md) first.

- Keep driver, session and cursor code in [Control My Mac](https://github.com/mohiwalla/control-my-mac). `bin/cmb` loads the installed `cmm`, so a rule fixed there applies here too.
- Work only in the user's running Chrome. Starting another one brings it to the front.
- Never navigate a tab the user opened. Open one with `cmb new`.
- Never turn an uncertain result into an automatic second click.
- Do not bring Chrome forward without `--foreground`. The user has to agree first.
- Use only the Python standard library and system tools. Keep private pages, screenshots and machine names out of Git.
- Run `python3 -m unittest discover -s tests`.
