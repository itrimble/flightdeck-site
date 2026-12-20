# Flightdeck

Find a coding session across Mac and Linux computers, read the last lines of output and open the exact tmux pane or iTerm2 split that needs a reply.

**[Start with the GitHub guide](docs/guide.md)** · [Watch the 35-second tour](https://flightdeck.remnantsecurity.com/#tour) · [Read the illustrated guide](https://flightdeck.remnantsecurity.com/guide/) · [Download the four-page PDF](guide/Flightdeck-Guide.pdf)

![Eight sample coding projects across three machines, with Atlas waiting for a reply](screens/fleet.webp)

*The Flightdeck desktop on Linux in Midnight. Sample sessions, 19 Dec 2026 UTC.*

## Try one workflow

| I want to… | How |
| --- | --- |
| [Find an agent](docs/guide.md#find-a-terminal) | Press **⌘K** on macOS or **Ctrl+K** on Linux. Try a folder and agent together. |
| [Search the terminal list](docs/guide.md#use-the-same-pane-from-a-shell) | In `flightdeck-tui`, press `/`, enter a project and an agent, then check the matching pane ID. |
| [Open the same pane in a shell](docs/guide.md#use-the-same-pane-from-a-shell) | Copy the ID from `flightdeck-tui --list`. Use `--session` to open it in watch mode. |
| [Reply from a phone](https://flightdeck.remnantsecurity.com/guide/#phone) | Use your private Tailscale Serve address, choose the card and check the split. |
| [Reconnect after sleep](docs/guide.md#when-a-machine-goes-offline) | Choose **Retry now** for the affected machine. Read the last lines before resending. |

## Availability

Flightdeck is in development. There’s no public installer yet.

Apple notarized the [Apple silicon app and disk image](docs/guide.md#install-the-mac-preview). I checked both with Gatekeeper on macOS 26.6.2 and 27.2. The test install and upgrade used a temporary home and simulated login items. I still need to check startup at a real desktop login.

On Omarchy, I checked the x86-64 Arch package in a disposable installation, including an upgrade and a clean reinstall. This repository hosts the public guide, sample media and website.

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
