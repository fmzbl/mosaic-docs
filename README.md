# Mosaic documentation and research

Current documentation, language papers, research studies, and presentations for
[Mosaic](https://github.com/fmzbl/mosaic), a structural expression language for LLM agent systems.

Start with the [language overview](LANGUAGE.md), [authoring guide](docs/AGENT_GUIDE.md),
[tutorial](docs/GUIDE.md), [specification](docs/SPEC.md), and [form reference](docs/REFERENCE.md).
The [host contract](docs/HOSTS.md), [standard library](docs/STD.md),
[API index](docs/STD_API.md), [context applications](docs/STD_CONTEXT.md),
[algebra](docs/ALGEBRA.md), [category system](docs/CATEGORY.md), and
[symbolic memory](docs/SYMBOLIC_MEMORY.md) cover integration and semantics.

## Papers and presentation

- [Language design paper](paper/paper.pdf) — [editable HTML](paper/paper.html).
- [Mosaic by Example](paper/mosaic-by-example.pdf) — [source](paper/examples-paper.md).
- [Semantics, Expansion, and Large Agent Systems](paper/mosaic-systems-paper.pdf) — [source](paper/systems-paper.md).
- [Categorical types and contracts](paper/category-paper.pdf) — [source](paper/category-paper.md).
- [The Mosaicgram](paper/mosaicgram-paper.pdf) — [source](paper/mosaicgram-paper.md).
- [Philosophy presentation](presentation/mosaic-philosophy.pdf) — [build instructions](presentation/README.md).

See [paper build instructions](paper/README.md) for reproducible PDF builds.

## Distinct research studies

These studies investigate different mechanisms and retain their own protocols,
results, source material, and reproducibility artifacts. They are working research
papers; their limitations and negative findings remain part of the record.

| Study | Paper |
| --- | --- |
| Lifetime-Budgeted Relational Memory | [PDF](papers/love-is-all-we-need/paper.pdf) · [source](papers/love-is-all-we-need/paper.tex) |
| Reciprocal Equilibria and Memory with Commitments | [PDF](papers/love-cooperative-equilibrium/paper.pdf) · [source](papers/love-cooperative-equilibrium/paper.tex) |
| Relational Inference, Informed Assistance, and Positive Evidence Sequence Models | [Overview](papers/love-relational-inference/README.md) · [PDF](papers/love-relational-inference/paper.pdf) |
| Revocable Evidence and the Limits of Computational Care | [PDF](papers/love-revocable-memory/paper.pdf) · [source](papers/love-revocable-memory/paper.tex) |
| Evidence, Reciprocal Memory, and Accountable Computational Care | [Overview](papers/love-counterfactual-reciprocity/README.md) · [PDF](papers/love-counterfactual-reciprocity/love-is-all-you-need.pdf) |

## Working with the implementation

The implementation, runnable examples, tests, changelog, and contribution
policy live in [fmzbl/mosaic](https://github.com/fmzbl/mosaic). This repository
owns the editable documentation. The crate carries a pinned reference snapshot
under `src/reference_docs`, so it stays self-contained and builds offline.
Keep the `mosaic` and `mosaic-docs` checkouts side by side. After changing a
reference source, run:

```bash
python3 tools/sync-reference.py ../mosaic
python3 tools/sync-reference.py ../mosaic --check
python3 paper/check-listings.py
```

Set `MOSAIC_REPO=/path/to/mosaic` for listing validation with a different checkout location.
Commit documentation edits here and the reviewed snapshot update in Mosaic.
[Contribution instructions](CONTRIBUTING.md) describe the remaining checks.

Licensed under [GPL-3.0-or-later](LICENSE), as in the original repository.
