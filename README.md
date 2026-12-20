# Flightdeck

Find a coding session across Mac and Linux computers, read the last lines of output and open the exact tmux pane or iTerm2 split that needs a reply.

**[Start with the GitHub guide](docs/guide.md)** · [Watch the 36-second tour](https://flightdeck.remnantsecurity.com/#tour) · [Read the illustrated guide](https://flightdeck.remnantsecurity.com/guide/) · [Download the four-page PDF](guide/Flightdeck-Guide.pdf)

![Eight sample coding projects across three machines, with Atlas waiting for a reply](screens/fleet.webp)

*The Flightdeck desktop on Linux in Midnight. Sample sessions, 20 Dec 2026 UTC.*

## Try one workflow

| I want to… | How |
| --- | --- |
| [Start my first shell](docs/guide.md#start-with-one-shell) | Press **N**. Confirm the machine, home folder and **Only a shell** before choosing **Start**. |
| [Find an agent](docs/guide.md#find-a-terminal) | Press **⌘K** on macOS or **Ctrl+K** on Linux. Try a folder and agent together. |
| [Search the terminal list](docs/guide.md#use-the-same-pane-from-a-shell) | In `flightdeck-tui`, press `/`, enter a project and an agent, then check the matching pane ID. |
| [Open the same pane in a shell](docs/guide.md#use-the-same-pane-from-a-shell) | Press **⌘O** on Mac or **Ctrl+O** on Linux in a session window. Use **Options** to change terminal apps. |
| [Reply from a phone](https://flightdeck.remnantsecurity.com/guide/#phone) | Use your private Tailscale Serve address, choose the card and check the split. |
| [Reconnect after sleep](docs/guide.md#when-a-machine-goes-offline) | Choose **Retry now** for the affected machine. Read the last lines before resending. |

## Availability

I’m testing Flightdeck 0.2.0 privately. There’s no public installer yet. This repository holds the guide, sample media and website.

- **[Apple silicon](docs/guide.md#install-the-mac-preview)**. Open Flightdeck Setup in the disk image. It includes Python and sets up your login items. Apple notarized the app, installer and disk image. I checked login on macOS 14.5 and installed the preview on 15.7.7. If the first launch takes longer than Setup expects, [check the installed copy](docs/guide.md#install-the-mac-preview) before trying again. I haven’t tested 14.4.
- **[Arch Linux and Omarchy](docs/guide.md#install-on-arch-linux-or-omarchy)**. The x86-64 package is unsigned. I tested the upgrade and the Omarchy 4.6.1 bar in a disposable Arch desktop running Sway. I reconnected to the same split after a dropped connection. Both shells that I was watching survived a service restart, reinstall and removal. Save your work before upgrading from 0.1.
- **[Phone browser](https://flightdeck.remnantsecurity.com/guide/#phone)**. The optional bridge stays off until you enable it. I tested a dropped connection in Safari 18.6 and Chrome 159 on Mac. On an iPhone, I used synthetic sessions and a simulated connection to check the keyboard and draft recovery. I haven’t tested a live connection over Tailscale on the phone.

For help, [contact support](mailto:iantrimble@remnantsecurity.com). Include your platform and the steps that triggered the problem. Keep private terminal output and hostnames out of public issues.

## Updating the pages

GitHub Pages serves the root of `main` at [flightdeck.remnantsecurity.com](https://flightdeck.remnantsecurity.com/).

1. Edit the Flightdeck product overlay in `site-templates/sites/flightdeck/`. The GitHub guide comes from `public/docs/guide.md` in that overlay. Keep configuration and recordings of real work outside this repository.
2. When editing the illustrated guide, refresh `public/guide/Flightdeck-Guide.pdf` from the served page in Chromium. Load all screenshots before printing. Use Letter paper with 0.45-inch vertical and 0.55-inch horizontal margins, tagged output and no headers or footers. Check the four pages and links before copying the same file into the preview download.
3. From the shared template checkout, run `npm ci` and `python3 sites/flightdeck/build.py`. The build prepares a temporary copy of the engine, renders the site and checks the product components.
4. Preview `previews/flightdeck/` locally. Check the tour, keyboard navigation, image captions, reduced motion and the guide at phone and desktop widths.
5. Copy the verified output here, including `CNAME` and `.nojekyll`. Remove obsolete generated assets from the change. Preserve `.github/` and this README.
6. Run `python3 -B .github/checks/site.py` and `node --check ui.js`. Open a pull request and wait for **Verify public site** before merging. Check HTTPS and the guide after deployment.

The desktop captures and phone browser examples use an isolated sample service. The public site has no connection to the private phone interface.
