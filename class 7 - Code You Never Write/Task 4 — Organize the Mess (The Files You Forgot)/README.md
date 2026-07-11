# Photo Gallery Cleanup — Findings

**10 photos, 616,087 bytes total.**

## Exact duplicates (SHA-256 match)
| Group | Files | Size | Keep | Remove |
|---|---|---|---|---|
| A | IMG_2041.jpg = IMG_2042.jpg | 30,280 B | IMG_2041.jpg | IMG_2042.jpg |
| B | IMG_2050.jpg = IMG_2051.jpg | 21,204 B | IMG_2050.jpg | IMG_2051.jpg |
| C | IMG_2070.jpg = IMG_2071.jpg | 12,458 B | IMG_2070.jpg | IMG_2071.jpg |

## Near-duplicates
| Files | Notes | Keep | Remove |
|---|---|---|---|
| IMG_2043.jpg | Same scene as 2041/2042, downscaled 800×600→780×585, recompressed, 9,986 B (lower quality) | IMG_2041.jpg | IMG_2043.jpg |

## Confirmed NOT duplicates (checked visually)
- **IMG_2060.jpg vs IMG_2061.jpg** — near-identical file size (28,342 vs 28,328 B) but different scenes. phash distance 36/64 confirms distinct.
- **IMG_2061.jpg vs IMG_2080.jpg** — both forest scenes, different location/framing.
- **IMG_2080.jpg** (421,547 B) — unique, no match found.

No ambiguous/uncertain cases — every pair resolved cleanly by hash + visual check.

## Space wasted
Removing 2042, 2043, 2051, 2071 recovers **73,928 bytes (~72.2 KB, ~12%)**.

## Actions taken (approved and executed)
- Copied 6 files to `keep/`
- Copied 4 files to `removed/` (moved, not deleted — recoverable)
- Logged every action + reason in `action_log.csv`
- Original upload zip never modified

## Method
1. SHA-256 hash → exact duplicates
2. Perceptual hash (phash/dhash/ahash) → near-duplicate candidates
3. Visual side-by-side contact sheets → confirmed every candidate before finalizing
