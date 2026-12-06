# Scientific Visualization

A Codex skill for creating and reviewing scientific figures. It covers uncertainty, missing measurements, accessible encodings, and publication exports.

## Using the skill

Point Codex to [SKILL.md](scientific-visualization/SKILL.md) and provide the data or figure. Include units, what counts as a replicate, and the intended audience or publication when you know them.

- “Plot each sample before and after treatment. Connect paired measurements and show the distribution of changes.”
- “Review this figure for misleading scales, unclear error bars, and labels that will be too small at the final size.”

## Examples

Both examples use fictional data and save a vector PDF.

- [Paired measurements](examples/paired_measurements.py) connects each specimen's readings and reports the mean paired change with its sample standard deviation.
- [Time series with a missing measurement](examples/missing_measurement.py) leaves a gap at a scheduled time. Marker shapes and line styles distinguish the traces.

Run from the repository root with Python and Matplotlib.

```sh
python -m pip install matplotlib
python examples/paired_measurements.py
python examples/missing_measurement.py
```

The PDFs are written to the current directory.
