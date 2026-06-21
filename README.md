# Environmental Data Tools

Interactive flow calculation tools built with Marimo notebooks. Designed for quick, one-off field measurements of volumetric discharge in open channels.

## Screenshots

> *Screen renders to be added.*

## Tools

| Notebook | Description |
|----------|-------------|
| **OpenChannel** | Calculates volumetric discharge rate in an open channel using the Manning/velocity-area method |
| **BucketFlow** | Calculates discharge using the bucket/timed-volume method (Volume ÷ Time) |
| **convertflow** | Converts between Gallons Per Minute (GPM) and cubic meters per second (m³/s) |

## Quick Start

```bash
# Install marimo
pip install marimo

# Run the gallery
marimo run gallery/
```

## Open Channel Flow Formula

```
Q = (w × d × l × a) / t × c
```

Where:
- **Q**: Volumetric discharge rate (m³/s)
- **w**: Average channel width (m)
- **d**: Average channel depth (m)
- **l**: Length of measurement strip (m)
- **a**: Roughness coefficient (0.8 for rough/boulder bed, 0.9 for smooth/mud-sand)
- **t**: Average float travel time (s)
- **c**: Correction factor (optional, default 1.0)

## Measurement Method

1. Measure stream width (w) and estimate average depth (d) — typically 40–60% of maximum depth
2. Mark a 3-meter strip along the bank that bisects the measurement area
3. Measure float travel time across the strip
4. Apply roughness coefficient based on bed material
5. Calculate discharge rate

## Requirements

- Python 3.8+
- `marimo` notebook runtime
