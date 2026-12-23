# Contributing to Mosaic documentation

Edit the sources in this repository. Runtime code, examples, and tests live in
[fmzbl/mosaic](https://github.com/fmzbl/mosaic).

After a language reference change:

1. Check the claims against the current implementation.
2. Run `python3 paper/check-listings.py` with `../mosaic` checked out, or set `MOSAIC_REPO`.
3. Rebuild affected papers using the commands in [paper/README.md](paper/README.md).
4. Run `python3 tools/sync-reference.py ../mosaic` and commit the updated snapshot in Mosaic.
5. Run the implementation checks listed in its `CONTRIBUTING.md`.

Preserve protocols, measured results, and negative findings alongside each
research paper. Label illustrative transcripts. Do not invent measurements.
