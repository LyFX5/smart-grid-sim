# smart-grid-sim

> Simulation engine for microgrid modeling and energy management experiments.

<!-- TODO: badges once the repo and PyPI project exist (PyPI version, Python versions, CI status, license) -->

**Status: alpha (`0.x`).** The public API may change between minor versions as the domain model matures. See [Stability and versioning](#stability-and-versioning).

---

## What this is

`smart-grid-sim` is the simulation core extracted from Smart Grid Lab (SGL): a Python engine that advances a microgrid through time under a given control or energy management strategy and reports what happened.

<!-- TODO: one or two sentences on the intended use. Research? Teaching? Strategy prototyping? Pick the honest one. -->

It deliberately contains **no** user interface, no Gymnasium interface and no plotting layer. Those live in separate packages that depend on this one:

|Package|Role|Depends on|
|---|---|---|
|`smart-grid-sim` (this repo)|Simulation engine|numpy, pandas|
|<!-- TODO: gym package name -->|Gymnasium environment for microgrid control|`smart-grid-sim`, `gymnasium`|
|<!-- TODO: app name -->|Dash/Plotly application|`smart-grid-sim` (optionally the gym package)|

## What this is not

<!-- TODO: be explicit. Candidates to confirm or delete: - Not a power-flow / network solver (is it? does it model AC/DC networks, or only energy balance at a single bus?) - Not a real-time controller or a hardware-in-the-loop tool - Not a substitute for a calibrated model of a specific site -->

---

## Installation

```bash
pip install smart-grid-sim
```

Requires Python >= 3.10.

For development:

```bash
git clone https://github.com/<you>/smart-grid-sim.git
cd smart-grid-sim
pip install -e ".[dev]"
```

---

## Quickstart

<!-- TODO: the shortest complete example that runs a simulation and looks at a result. Ideal shape: build a microgrid -> choose a strategy -> run -> inspect results. Keep it under ~20 lines and make sure it is tested, so it never rots. -->

```python
import smart_grid_sim as sgs

# TODO
```

---

## Concepts

This section is the engine's contract with its users. It records modeling choices so that a reader can tell a deliberate decision from an accident.

### System boundary

<!-- TODO: What is inside the simulated system and what is an external input? For example: which of load, generation, prices, weather are exogenous time series, and which are computed? -->

### Time model

<!-- TODO: answer each: - Fixed or variable timestep? Default step length? - Who owns the clock: the engine, or the caller? - Can the simulation be advanced one step at a time by an external driver (required for a Gymnasium layer), or does it only run a full horizon? - What happens at the end of the horizon? -->

### State

<!-- TODO: What is the state of the system between steps? (e.g. battery state of charge, electrolyzer status, hydrogen tank level, ...) Which quantities are state, which are derived, which are inputs? -->

### Actions and control

<!-- TODO: What can a strategy decide? In what form (setpoints, modes, priorities)? How does the engine treat infeasible requests: clip, reject, or raise? -->

### Units and sign conventions

Unit and sign confusion is the most common silent error in energy models. State them once, here.

|Quantity|Unit|Sign convention|
|---|---|---|
|Power|<!-- TODO: kW? W? -->|<!-- TODO: e.g. positive = ... -->|
|Energy|<!-- TODO -->|<!-- TODO -->|
|Battery power|<!-- TODO -->|<!-- TODO: positive when charging or discharging? -->|
|Grid exchange|<!-- TODO -->|<!-- TODO: positive when importing or exporting? -->|
|Hydrogen flow / volume|<!-- TODO -->|<!-- TODO -->|
|Time|<!-- TODO -->|<!-- TODO: timezone handling, timestamp convention (interval start or end?) -->|
|Cost / price|<!-- TODO: currency, per unit -->|<!-- TODO -->|

---

## Components

<!-- TODO: list what the engine can model today. For each component, one line on its fidelity. Fidelity matters: "constant efficiency" and "efficiency curve with degradation" are very different claims. -->

|Component|Model|Key assumptions|
|---|---|---|
|<!-- TODO: e.g. Battery -->|<!-- TODO -->|<!-- TODO -->|
|<!-- TODO: e.g. PV -->|<!-- TODO -->|<!-- TODO -->|
|<!-- TODO: e.g. Electrolyzer -->|<!-- TODO -->|<!-- TODO -->|
|<!-- TODO: e.g. Load -->|<!-- TODO -->|<!-- TODO -->|
|<!-- TODO: e.g. Grid connection -->|<!-- TODO -->|<!-- TODO -->|

---

## Scope and known limitations

What the engine **does not represent**. A model is defined as much by its omissions as by its contents.

<!-- TODO: list known omissions and simplifications. Prompts to consider: - Degradation and aging (batteries, stacks) - Thermal behavior and temperature dependence - Start-up, shutdown and ramping dynamics - Network constraints, voltage and frequency - Forecast error (does the strategy see the true future or a forecast?) - Sub-timestep dynamics - Stochastic behavior and failures -->

## Validation

<!-- TODO: Be honest and specific about what has been compared against reality, if anything. Options: compared against measured data from system X / against another simulator / unit-tested against analytical cases / not yet validated. "Not yet validated" is an acceptable and useful statement. -->

---

## Package structure

<!-- TODO: brief map of the public modules once the API is settled. -->

```
src/smart_grid_sim/
├── __init__.py
└── ...  # TODO
```

Only names exported from the top-level package or documented in this README are considered public API. Anything prefixed with an underscore, or not documented here, may change without notice.

---

## Stability and versioning

The project follows [Semantic Versioning](https://semver.org/). While the major version is `0`, minor releases (`0.x.0`) may include breaking changes, which are listed in CHANGELOG.md.

---

## Development

```bash
pip install -e ".[dev]"
ruff check .
pytest
```

<!-- TODO: add notes on how to run type checks, build docs, or regenerate any data. -->

## Contributing

<!-- TODO: policy on issues and pull requests. -->

## Citation

<!-- TODO: if you want it cited, add a CITATION.cff and a short BibTeX entry here. -->

## License

<!-- TODO: state the license you choose; it must match the `license` field in pyproject.toml and the LICENSE file. -->

## Acknowledgements

<!-- TODO: optional. -->
