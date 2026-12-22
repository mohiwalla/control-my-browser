---
name: control-my-browser
description: Read and act on pages in the user's real, signed-in Chrome on the Mac with the `cmb` command, in tabs they are not looking at. Use when a task needs a site the user is logged in to. For public pages, use your own browser. For Mac apps, use control-my-mac.
---

# control-my-browser

`cmb` acts on page elements in any Chrome tab without selecting it. It shares sessions and the visible cursor with `cmm` from the control-my-mac skill. Run `cmb <command> --help` for options.

If `cmb` is not found, try `~/.local/bin/cmb`. If it is not there either, follow https://raw.githubusercontent.com/mohiwalla/control-my-browser/main/llms.txt.

## Loop

Choose one short session name per task and use it on every call: `export CMM_SESSION=<task>`.

1. `cmm windows --app "Google Chrome"` gives `pid` and `window`. `cmb attach --pid P --window W` lists tabs. If it says to ask the user, ask, then repeat with `--foreground`: Chrome comes forward once and may show an **Allow** button they must click.
2. `cmb new URL` opens your own tab and prints its number. It shows for under a second before the user's tab returns, so open one and reuse it. Do not open one while the user is typing in Chrome.
3. `cmb read --tab N`, then `cmb click|type|select|scroll --tab N --ref p1:3`, `cmb goto --tab N URL`, `cmb screenshot --tab N out.png`. Use `cmb type --text -` with stdin for anything private.
4. Read again to confirm the effect.
5. `cmb finish` always, including after a failure. It removes the cursor. Nothing closes the tab you opened, so tell the user it is there.

## Rules

- Never click again because a result was unclear. Read first: the first click may have worked.
- Never navigate or change a tab the user has open for something else, unless they asked for that.
- Do not start a second Chrome on the Mac. It jumps in front of the user.
- This is the user's real account. Get their approval before sending, buying, deleting or publishing.
