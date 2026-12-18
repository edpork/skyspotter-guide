# SkySpotter User Guide

Read the guide: <https://edpork.github.io/skyspotter-guide/>

To update it, edit `guide.md`, set `UPDATED` in `build.py`, run `python3 build.py` (needs `pip install markdown`), then print `index.html` to `SkySpotter-User-Guide.pdf`.

The Credits page is built from `firmware/assets/logos/CREDITS.md` in the firmware repository: update `SOURCE` and `UPDATED` in `build_credits.py`, then run `python3 build_credits.py /path/to/SkySpotter/firmware/assets/logos/CREDITS.md`.

SkySpotter displays carry a QR code with this address, so keep the repository name unchanged.
