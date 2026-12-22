---
name: update-fusion-archive
description: "Updates the published Fusion archive design/fusion/megazillo.f3z from a .f3z exported by hand from Fusion: removes the Windows user name that Fusion writes into it, checks that nothing personal is left and that the external models are inside, updates the version in the docs. Use after a new version of the Fusion design \"megazillo\", when the maintainer has exported a .f3z or asks to clean, update or publish the Fusion file, or when the Git hook refuses the archive. To publish the archive and the 3D page together: publish-design."
---

# Fusion archive of the enclosure (`design/fusion/megazillo.f3z`)

The repository is public. A `.f3z` written by Fusion holds local paths with the Windows user name
(`C:/Users/<name>/...`), inside zstd-compressed entries: `unzip` and `grep` do not see them. **Never commit an export
as it comes out of Fusion**, and never conclude "nothing personal" from a plain `grep`.

## 1. Export, by hand

Ask the maintainer: open the saved design "megazillo" (no asterisk in the title), File > Export, type `.f3z`, on the
computer. Any folder will do (often `Downloads`).

Not through the API: `createFusionArchiveExportOptions` writes a `.f3d` without the external models, which Fusion
refuses to open from a file. Do not break the links in a loop to work around it (`breakLink` on ~110 occurrences froze
Fusion for more than 45 minutes on 2026-12-22).

## 2. Clean and check

```bash
C=.claude/skills/update-fusion-archive/scripts/clean_f3z.py
uv run --script $C "<export>.f3z" design/fusion/megazillo.f3z
uv run --script $C --check design/fusion/megazillo.f3z design/blender/fusion_export/parts.json
```

The first command replaces the user name by a placeholder of the same length and writes the output only if nothing
personal is left (paths, that name anywhere, e-mail addresses, WSL paths) and every external model is present. It
prints the design version: it must be the version just saved. The second one is what the Git hook runs; it also fails
when the archive is older than the Fusion export of the mockup.

A `LEFT` line: look at what it is before anything else. Extend the script if it is personal; never bypass the check.

## 3. Open it again in Fusion

Needed when the script or the Fusion version changed since the last archive; otherwise offer it. The maintainer opens
the cleaned file (File > Open, from the computer) into a **throwaway** cloud folder, never `megazillo/`. Then compare,
read only, with the original design: occurrences, bodies, total volume, timeline length, user parameters, no feature in
error. Close without saving; the maintainer deletes the folder.

## 4. Docs and commit

- Version number of the archive: `README.md`, `README.fr.md`, `docs/enclosure.md` (§ 13), `docs/fr/enclosure.md`.
- New third-party model in the design: add it to `LICENSE-CC-BY-4.0.md`.
- Commit only when asked. Each archive adds about 16 MB to the history: one per published version of the design, not
  one per try.
