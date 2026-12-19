# Flightdeck website

[Flightdeck for Mac and Linux](https://flightdeck.remnantsecurity.com/) and its [user guide](https://flightdeck.remnantsecurity.com/guide/) are static pages served from the root of `main` by GitHub Pages.

## Updating the pages

1. Edit the Flightdeck product overlay in `site-templates/sites/flightdeck/`. Keep authenticated services, configuration and recordings of real work outside this repository.
2. From the shared template checkout, run `npm ci` and `python3 sites/flightdeck/build.py`. The build prepares a temporary copy of the engine, renders the site and checks the product components.
3. Preview `previews/flightdeck/` locally. Check the tour, keyboard navigation, image captions, reduced motion and the guide at phone and desktop widths.
4. Copy the verified output here, including `CNAME` and `.nojekyll`. Remove obsolete generated assets from the change. Preserve `.github/` and this README.
5. Run `python3 -B .github/checks/site.py` and `node --check ui.js`. Open a pull request and wait for **Verify public site** before merging. Check HTTPS and the guide after deployment.

The tour and gallery show single windows of the Qt application connected to an isolated sample service. The public site has no connection to the private phone interface.
