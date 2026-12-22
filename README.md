# Control My Browser

Let an agent work in the Chrome you are already signed in to, in a tab you are not looking at.

It adds the `cmb` command to [Control My Mac](https://github.com/mohiwalla/control-my-mac), which provides the driver connection and the agent's visible cursor.

This is early. The commands work, but have had far less testing than Control My Mac. [What is known and what is not](docs/design.md).

## Before you install

- Any program running as you can ask Cua Driver for access to your logged-in pages. Chrome asks you to approve a connection, and that approval can last for hours.
- On macOS 27, CuaDriver needs Full Disk Access, because Chrome's connection file is in a protected folder. That lets it read almost all your files.

Use it only on a Mac where you trust what runs.

## Install

On the Mac, with Control My Mac in the folder next to this one:

```bash
../control-my-mac/install.sh --signed-in-chrome
./install.sh
```

Then:

1. Turn on **CuaDriver** under Privacy & Security, Full Disk Access.
2. In Chrome, open `chrome://inspect/#remote-debugging` and tick the box that allows it.

To use it from another machine, install `cmm-remote` there as described in Control My Mac and link it a second time: `ln -s cmm ~/.local/bin/cmb`.

## Use

```bash
cmm windows --app "Google Chrome"
cmb attach --pid 501 --window 1234 --foreground   # click Allow in Chrome
cmb new https://example.com
cmb read --tab 2
cmb click --tab 2 --ref p1:3
cmb finish
```

[The agent skill](skill/SKILL.md) describes the full workflow.

## Test

```bash
python3 -m unittest discover -s tests   # needs ../control-my-mac or CONTROL_MY_MAC
```

## License

[MIT](LICENSE)
