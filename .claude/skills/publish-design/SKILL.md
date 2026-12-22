---
name: publish-design
description: "Publishes a new version of the Megazillo enclosure design on GitHub: runs the skills update-fusion-archive (design/fusion/megazillo.f3z) and update-mockup (Blender mockup, GLB, 3D page) on the same version of the Fusion design, then README renders, docs, commit, push and check of the deployed page. Use when asked to publish the design, a new version of the enclosure, or \"the Fusion file and the 3D page\" together. For only one of the two, use its own skill."
---

# Publish a version of the enclosure design

Order of the steps only: how to do each one is in the skill it names. Load that skill when its step starts.

## 1. One version for everything

The Fusion design "megazillo" must be saved (no asterisk in the title); saving a new version is the maintainer's
decision. Note its number N and compare it with what is published:

```bash
python3 -c "import json; print(json.load(open('design/blender/fusion_export/parts.json'))['source'])"
uv run --script .claude/skills/update-fusion-archive/scripts/clean_f3z.py --check design/fusion/megazillo.f3z
git status --short
```

Files changed by something else: leave them out of the commit, and say so.

## 2. Fusion archive: skill `update-fusion-archive`

First, because the export is done by hand: ask the maintainer for it now, and go on with step 3 meanwhile. The script
must print version N.

## 3. Mockup and 3D page: skill `update-mockup`

From its step 0 (Fusion export, which must record version N, not modified) to its step 3 (page checked). A plate hidden
in Fusion does not show on the page: check that the visible variants are the intended ones.

## 4. What follows from the design

- README renders (`design/blender/scripts/render_readme.py`), if the enclosure changed visibly.
- Print files (`print/README.md`), if a printed part changed.
- Docs, in English and in French: version of the design, dimensions, new third-party models in the licence file.

## 5. Commit and push, when asked

One commit for the archive, the mockup and the docs of version N. The Git hook checks the GLB and the archive: when it
refuses, go back to the step concerned, never `--no-verify`. Push `main` only.

## 6. After the push

The workflow `pages.yml` deploys the page when the GLB or the page changed: wait for its run to succeed
(`gh run list --workflow pages.yml --limit 1`), then check that https://docteurzoidberg.github.io/megazillo/ serves
the new GLB. The private artifact of the page: only when the maintainer asks.
