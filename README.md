# How does premium income affect ruin probability?

**Python · Synthetic demonstration**  |  [Portfolio](https://github.com/ChenLiu22)

Simulate 20,000 ten-year paths with four claims per year on average, exponential severity with mean one and five units of starting capital. Compare annual premium rates on identical paths. The margin is a normal approximation for Monte Carlo error only.

## Run locally

Python 3.10+ with the standard library. No downloads or credentials are required after cloning.

```bash
python3 demo.py
```

## Example output

```text
Premium 4.0 | ruin 51.85% +/- 0.69% (95%)
Premium 4.5 | ruin 36.68% +/- 0.67% (95%)
Premium 5.0 | ruin 25.09% +/- 0.60% (95%)
Premium 6.0 | ruin 12.10% +/- 0.45% (95%)
```

Higher premium rates lower the observed frequency of ruin. Severity assumptions remain fixed across scenarios.

## Scope

This AI-assisted portfolio example uses synthetic inputs and includes sanity checks. It contains no employer code, competition data or original coursework.
