# Flightdeck quick start

[Watch the desktop tour](https://flightdeck.remnantsecurity.com/#tour) · [Illustrated user guide](https://flightdeck.remnantsecurity.com/guide/) · [Download the PDF](../guide/Flightdeck-Guide.pdf) · [Reconnect](#when-a-machine-goes-offline)

Flightdeck shows coding sessions on your Macs and Linux computers. This guide covers the development build. The website uses sample sessions. It cannot open a connection to your machines.

## Install the Mac preview

There’s no public download yet. If you have the Apple silicon preview, use the disk image. Apple notarized both the app and the disk image. I checked them on macOS 26.6.2 and 27.2. The app declares 14.4 as its minimum, which I haven’t tested.

1. Install Homebrew Python 3.10 or later with `brew install python`. Save drafts and quit Flightdeck before updating.
2. Open `Flightdeck-0.1.0-macOS-arm64.dmg` and read the setup instructions. Copying just the app leaves out the service that finds your sessions.
3. Run `/Volumes/Flightdeck/install` in Terminal, without `sudo`. If the volume name differs, drag the `install` file into Terminal and press Return.
4. Eject the image. Click the plane in the menu bar. Add `~/.local/bin` to your PATH if you want to run `flightdeck-tui` from a shell.

To check the download, run `shasum -a 256 Flightdeck-0.1.0-macOS-arm64.dmg` from its folder. The SHA-256 for this preview is `e4739f8199399e566a8b02928dff947c8df2640ee18d686e92872f85bb7dca13`.

## Find a terminal

1. Choose **Terminals**. The shortcut is **⌘K** on a Mac and **Ctrl+K** on Linux. Leave live typing or the message editor first.
2. Try a project and agent together, such as `atlas codex`. This searches across machines, even when the grid is filtered. Choose **All sessions** to include ordinary shells.
3. Check the machine, folder and pane ID. Press Return to open a window in watch mode. Opening the same pane again brings its window forward.

![The Atlas search returns one Codex split on Forge Linux](../screens/match.webp)

*The desktop picker on Linux finds the Atlas route import. Sample sessions, 19 Dec 2026 UTC.*

Press **O** on a project to open its current terminal directly. Use **N** to start a new tmux session on an online computer. Choose an existing folder and an installed agent or **Only a shell**. If confirmation times out, look for the new pane before starting another.

## Use the same pane from a shell

To follow the split in a local terminal window, choose **Open in Terminal** on a Mac or **Open in terminal app** on Linux. macOS may ask for permission to control Terminal. You can also choose **Copy terminal command** and paste it into a shell where `flightdeck-tui` is on your path.

![Flightdeck on a Mac watching the Atlas route import on Forge Linux](../screens/terminal.webp)

*The Mac viewer is watching Codex in the second Atlas split. Sample sessions, 19 Dec 2026 UTC.*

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

Use your SSH host in place of `my-linux`. Check that the remote computer can run Python 3 and tmux without an interactive sign-in.

```sh
ssh -o BatchMode=yes my-linux 'python3 --version && tmux -V'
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

Use your computer’s private Tailscale Serve address while signed in as its owner. Keep the bridge private. Search for the project, tap the card and select a split at the top. Check the machine and folder. Use **Message** for a whole reply or **Type live** for individual keys.

![The Codex split in Atlas shown in the phone browser with live typing off](../screens/phone-codex.png)

*The phone view in a 390 × 844 browser window with Codex selected. Sample sessions, 19 Dec 2026 UTC.*

Changing splits or leaving the phone page stops live typing. Use the desktop to start sessions or transfer files. [See both phone screens](https://flightdeck.remnantsecurity.com/guide/#phone).

## When a machine goes offline

- Wake the computer, select it and choose **Retry now**. In the terminal client, choose its number and press **r**. Other machines keep working.
- Wait for fresh output and check the pane ID. If a send was interrupted, look for the message before resending it.
- For a missing session, clear filters and run `tmux list-panes -a` on the host. An ordinary terminal can appear without an interactive screen.
- If an external terminal won’t open, use **Copy terminal command** and check that `flightdeck-tui --list` works in your shell.

For help, [email support](mailto:iantrimble@remnantsecurity.com) with the platform, steps and error. Omit keys, machine names and private terminal output.
