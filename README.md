# Odor2MS Dataset

Odor2MS is a benchmark dataset for natural-language text-to-MS generation. This repository releases the paired benchmark split used in the main experiments of the accompanying paper.

## Released files

- `data/train.jsonl`
- `data/val.jsonl`
- `data/test.jsonl`
- `data/summary.json`

Each JSONL record contains two fields:

- `text`: normalized odor description in natural language
- `ms`: a length-401 GC-MS intensity vector over the integer `m/z` grid `[0, 400]`

## Current release

This public release contains:

- 3147 cleaned paired text-MS samples
- train/validation/test splits of `2538 / 306 / 303`
- summary statistics and filtering metadata in `data/summary.json`

## Access to extended resources

This repository intentionally releases only the benchmark subset used in the main experiments. Additional metadata, unpaired spectra, and intermediate processing artifacts are not redistributed here.

Researchers interested in the extended resources may contact the authors for academic use.

## File format

Example record:

```json
{"text": "mild, oily-green, somewhat vegetable odor.", "ms": [0.0, 0.0, ...]}
```

## Citation

If you use this dataset, please cite the accompanying paper:

```bibtex
@article{gcmd_odor2ms_2026,
  title   = {GCMD: A Gated Cross-Attention and Mixture-of-Experts Diffusion Model for Text-to-MS Generation},
  author  = {Fang, W. P. and collaborators},
  journal = {To appear},
  year    = {2026}
}
```

## Contact

For questions about the dataset or requests for the extended resources, please contact the authors.
