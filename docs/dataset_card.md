# Dataset Card

## Task

Natural-language text-to-MS generation.

## Modality

- Input: odor description text
- Output: normalized GC-MS spectrum vector

## Representation

- Spectrum length: 401
- `m/z` range: `[0, 400]`
- Intensity normalization: base-peak normalized to `[0, 1]`

## Split

- Train: 2538
- Validation: 306
- Test: 303

## Source overview

The released benchmark subset is derived from public odor-description resources and public GC-MS resources through identifier-based pairing, normalization, and ambiguity filtering.

## Release policy

Only the benchmark subset used in the paper is released here. Extended metadata and intermediate artifacts are retained offline and may be shared upon reasonable academic request.
