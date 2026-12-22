# How it works

`cmb` is one Python file. It loads `cmm` from [Control My Mac](https://github.com/mohiwalla/control-my-mac) as a module, so both share the driver connection, the sessions, the cursor and the rule that an uncertain action is never repeated.

Cua Driver connects to the Chrome that is already running and acts on page elements. A tab does not have to be selected, so the user can look at another one.

## Tabs

- `attach` refuses a window it cannot match to one exact browser window.
- Tab ids change on every read. `new` recognises its tab by address, not by id.
- Opening a tab makes Chrome come to the front, whether through a link, the New Tab button or Cmd+T. `cmm-cursor hold` runs meanwhile and gives the front back, unless a key or mouse press shows the user switched. In four tests Chrome held the front for up to 20 ms and its window never showed on top.
- `new` then selects the user's tab again. That needs an unlocked screen and a tab title no other tab shares. A key typed in Chrome at that moment can land in the new tab.

## Known limits

- Starting a new Chrome process brings it to the front, even when asked not to. `cmb` only attaches to a Chrome that is already running.
- With many tabs open, the driver cannot turn on Chrome's remote debugging itself (it looks for the new tab's Close button too early). `cmb attach` then asks for it to be turned on by hand.
- Chrome must come forward once to approve a connection. The approval lasts up to 8 hours, or 30 minutes without use, but it was needed again a few minutes after the only session finished.
- The cursor follows a Chrome page control only when its tab is showing and its name is unique in the window.
- There is no command to close a tab.
- Clicking and typing in a page have been checked by hand, once, with Chrome already in front. Repeated runs behind another app, and while the user types in a different tab, are still to do.
