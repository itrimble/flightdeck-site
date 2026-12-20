# Flightdeck quick start

[Watch the desktop tour](https://flightdeck.remnantsecurity.com/#tour) · [Illustrated user guide](https://flightdeck.remnantsecurity.com/guide/) · [Download the PDF](../guide/Flightdeck-Guide.pdf) · [Reconnect](#when-a-machine-goes-offline)

Flightdeck shows coding sessions on your Macs and Linux computers. This guide covers preview 0.2.0. The website uses sample sessions. It cannot open a connection to your machines.

## Install the Mac preview

There’s no public download yet. For the private preview, use the Apple silicon disk image. Apple notarized the app, Flightdeck Setup and the disk image. Setup includes Python. The minimum version is macOS 14.4. My oldest test system ran 14.5.

1. Save drafts. If you’re updating, quit Flightdeck from the plane in the menu bar.
2. Check the disk image with `shasum -a 256 Flightdeck-0.2.0-macOS-arm64.dmg`. Compare the result with the checksum below.
3. Open the disk image and double-click **Flightdeck Setup**. Choose **Install** or **Update**. Setup installs the app and login items, then checks that the session service answers.
4. Choose **Open Flightdeck**, then eject the disk. Click the plane to reopen the window. Add `~/.local/bin` to your PATH if you use the text client.

If macOS asks whether to open Flightdeck, choose **Open**. The first check can time out while that prompt is on screen. Wait for the plane in the menu bar, then run `~/.local/bin/flightdeck-tui --list`. An empty list is normal before you start a session. If the command finishes without an error and **Check again** offers an update, close Setup. The service is already running.

To remove the app and login items, quit Flightdeck. Open Setup again, choose **Remove Flightdeck**, then **Move to Trash**. Your settings remain available for a later install.

**Mac disk image SHA-256**

`08bbbabfd9cef8871a5efe6cac9efb4ae9ef4a517b5459c71925f55979aec77e`

## Install on Arch Linux or Omarchy

Use the x86-64 package in the ZIP. **Before upgrading from 0.1, save your work in tmux.** If the old service started your tmux server, stopping it can end all sessions on that server. Version 0.2.0 starts new servers separately.

Run `sha256sum Flightdeck-0.2.0-1-Arch-x86_64.zip` in the download folder. Compare the result with **Linux ZIP SHA-256** below before extracting it. If the numbers match, unzip the archive, open a terminal in the extracted folder and run these checks as your normal user.

```sh
uname -m
sha256sum -c flightdeck-0.2.0-1-x86_64.pkg.tar.zst.sha256
pacman -Qip ./flightdeck-0.2.0-1-x86_64.pkg.tar.zst
```

**Linux ZIP SHA-256**

`9888519fad714107c5fd60104e49319e9d235fecf81c30bed2183d5ec666e808`

**Arch package SHA-256**

`cfc717b209834f1a214ea6b6e7acbcb3b6a2d329fd79121dbebe402c10e02d76`

Proceed only if the machine is x86-64, the package name and checksum match and you trust the source. The package is unsigned. Keep your package manager’s signature policy in place.

```sh
sudo pacman -U ./flightdeck-0.2.0-1-x86_64.pkg.tar.zst
systemctl --user daemon-reload
systemctl --user enable --now flightdeck.service
```

After an upgrade, run `systemctl --user restart flightdeck.service`. Open Flightdeck. For help, check `systemctl --user status flightdeck.service` and the included `START-HERE.md`.

### Add the Omarchy bar widget

Check `command -v flightdeck flightdeck-tui`. Both should point to `/usr/bin` for the package. Keep any personal widget edits before refreshing an older copy.

```sh
mkdir -p ~/.config/omarchy/plugins/ian.flightdeck
cp -Ri /usr/share/flightdeck/plugin/. ~/.config/omarchy/plugins/ian.flightdeck/
omarchy bar put ian.flightdeck --section right
```

Open the plane in the bar. Select a card to open the project, or choose **Open in a terminal** for the text client. If the local service is stopped, choose **Start the service**.

## Start with one shell

Choose **New session** or press **N**. Confirm the computer and home folder (`~`). Leave **Only a shell** selected and choose **Start**. The machine needs tmux. To start an agent instead, choose an existing project folder and an agent installed there.

## Find a terminal

A card groups the splits in one tab or tmux window. Open it to see the session that needs attention first. When two splits have the same status, the Arch preview prefers the coding agent. Use **Terminals** to pick a specific split.

1. Choose **Terminals**. The shortcut is **⌘K** on a Mac and **Ctrl+K** on Linux. Leave live typing or the message editor first.
2. Try a project and agent together, such as `atlas codex`. This searches across machines, even when the grid is filtered. Choose **All sessions** to include ordinary shells.
3. Check the machine, folder and pane ID. Press Return to open a window in watch mode. Opening the same pane again brings its window forward.

![The Atlas search returns one Codex split on Forge Linux](../screens/match.webp)

*The desktop picker on Linux finds the Atlas route import. Sample sessions, 20 Dec 2026 UTC.*

Press **O** on a project to open its current terminal directly. Use **N** to start a new tmux session on an online computer. Choose an existing folder and an installed agent or **Only a shell**. If confirmation times out, look for the new pane before starting another.

## Use the same pane from a shell

Press **⌘O** on Mac or **Ctrl+O** on Linux from a session window in watch mode. Choose an installed terminal. Flightdeck remembers your choice. **Options** or **⌘Shift+O** on Mac and **Ctrl+Shift+O** on Linux let you switch.

![The Mac chooser shows Terminal and iTerm2 for a specific Linux pane](../screens/terminal-apps.webp)

*Selecting a local terminal for a Linux pane on a Mac. Sample sessions, 20 Dec 2026 UTC.*

If macOS denies access, choose **Open Automation settings** and allow Flightdeck to control the selected app. You can also choose **Copy command** and paste it into a shell where `flightdeck-tui` is on your path.

![Flightdeck on a Mac watching the Atlas route import on Forge Linux](../screens/terminal.webp)

*The Mac viewer is watching Codex in the second Atlas split. Sample sessions, 20 Dec 2026 UTC.*

Press **C** to open **Arrange**. Choose System, Midnight, Lagoon, Daylight, Dusk or High contrast. Turn on **Less motion** to stop transitions.

On Arch, the current theme has keyboard focus. Use the arrow keys to move between colors and Space to apply one. Tab and Shift+Tab move through the other settings. Press Esc to close. On the Mac preview, click a theme.

Run `flightdeck-tui` on the computer running the Flightdeck service. Press `/` in the list and enter `atlas codex`. Search terms can match the machine, folder, project, agent or topic in any order. They have to match the same split.

Press Return to keep the results. Check the agent and ID under the title. Use the arrows to move between matches and press Return to watch one. If the split disappears, the viewer waits for it with typing off. Press Esc to go back and Esc again to clear the search.

To jump straight to a pane next time, list the IDs from a shell.

```sh
flightdeck-tui --list
```

The first column identifies the exact session. The other columns show the machine, agent, access and project. Here’s the sample row for Atlas.

```text
forge/tmux:%12    forge    codex    live    Atlas
```

Copy the full ID from your own list, including the machine name. An exact search for `forge/tmux:%1` won’t select `forge/tmux:%12`.

```sh
flightdeck-tui --session 'forge/tmux:%12'
```

| Access | What you can do |
| --- | --- |
| `live` | Watch the pane. Press Return to start sending keys, then **Ctrl+]** to stop. |
| `record` | Read a saved transcript. It has no input controls. |
| `no screen` | Check the job’s status. Return to its original terminal for access. |

While typing, Escape goes to the remote program. Stop typing before using Escape to return to the list. Closing the viewer leaves the tmux session running.

## Connect another machine

Use your SSH host in place of `my-linux`. On Linux, check that Python 3.10 or later and tmux run without an interactive sign-in.

```sh
ssh -o BatchMode=yes my-linux 'python3 --version && tmux -V'
```

On a Mac with the Apple silicon preview installed, check its bundled Python directly. This avoids asking macOS to install developer tools. Replace `my-mac` with the SSH alias.

```sh
ssh -o BatchMode=yes my-mac '/Applications/Flightdeck.app/Contents/Resources/runtime/bin/python3 -I -B --version'
```

Add the machine to `~/.config/flightdeck/config.json` on the computer running Flightdeck. Keep existing entries. Give each machine a unique lowercase ID. Use `null` for this computer.

```json
{
  "machines": [
    { "id": "desk", "name": "Desk", "ssh": null },
    { "id": "forge", "name": "Forge Linux", "ssh": "my-linux" }
  ],
  "cursorCloud": false
}
```

Restart the Flightdeck service after editing. Run the agent inside tmux for an interactive pane. On a Mac, iTerm2 also works with its Python API enabled and the `iterm2` module available to the probe.

## Reply from a phone

Phone access is off by default. On a Mac, opt in through Setup. On Arch, start the bridge with `python3 -B /usr/share/flightdeck/flightdeck_web.py`. Follow the [private setup instructions](https://flightdeck.remnantsecurity.com/guide/#phone) and open the private Tailscale Serve address as its owner. Search for the project, tap the card and select a split at the top. Check the machine and folder. Use **Message** for a whole reply or **Type live** for individual keys.

![The Codex split in Atlas shown in the phone browser with live typing off](../screens/phone-codex.png)

*The phone view in a 390 × 844 browser window with Codex selected. Sample sessions, 20 Dec 2026 UTC.*

Changing splits or leaving the phone page stops live typing. Each split keeps its own unsent draft while the page stays open. After reconnecting, check the last lines before sending anything again. Use the desktop to start sessions or transfer files. [See both phone screens](https://flightdeck.remnantsecurity.com/guide/#phone).

## When a machine goes offline

- Wake the computer, select it and choose **Retry now**. In the terminal client, choose its number and press **r**. Other machines keep working.
- If a machine never connects, try the [SSH check](#connect-another-machine). A password prompt or a startup script that waits for a key can stall the connection. Keep interactive prompts in interactive shells.
- Wait for fresh output and check the pane ID. If a send was interrupted, look for the message before resending it.
- For a missing session, clear filters and run `tmux list-panes -a` on the host. An ordinary terminal can appear without an interactive screen.
- If the bar falls behind, check the main window or `flightdeck-tui --list`. They get updates directly from the service. On Omarchy, refresh the optional widget from `/usr/share/flightdeck/plugin/` after upgrading the package.
- If an external terminal won’t open, use **Copy command** and check that `flightdeck-tui --list` works in your shell.

For help, [email support](mailto:iantrimble@remnantsecurity.com) with the platform, steps and error. Omit keys, machine names and private terminal output.
