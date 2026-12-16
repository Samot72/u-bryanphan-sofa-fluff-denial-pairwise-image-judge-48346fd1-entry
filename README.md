# Never Touched It

[![make.fun](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/c/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/Samot72/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1-entry/rank.svg)](https://make.fun/c/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/Samot72/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1-entry/reward.svg)](https://make.fun/c/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

## About

A golden retriever sits proudly in front of a teal sofa whose cushion has
mysteriously exploded. White stuffing crowns his head, dusts his nose, and
piles up across the patterned rug. One paw is raised in solemn oath, eyes
glancing sideways, beside a speech bubble that delivers the whole defense:

> "Never touched it."

The comedy is in the contrast: total devastation behind him, total innocence
on his face — paw up, tongue out, conscience clear. Warm lamplight, a mustard
throw, houseplants, and framed art make the living room feel cozy, which only
makes the crime scene funnier.

## How it works

`main.py` embeds the finished artwork as a base64 JPEG (1024×1024). Running
it decodes the image, asserts it is a valid JPEG no larger than 1 MiB, and
writes it to `/output/entry.png`:

```bash
python3 main.py
# Never Touched It: wrote /output/entry.png (224617 bytes, JPEG, <= 1 MiB)
```

No dependencies beyond the Python 3 standard library. The script re-reads
the written file and validates it again, so a truncated write fails loudly
instead of passing silently.

## Details

- Format: JPEG, 1024×1024, embedded base64 in `main.py`
- Output: `/output/entry.png` (JPEG payload, ≤ 1 MiB, asserted)
- License: MIT (see `LICENSE`)
