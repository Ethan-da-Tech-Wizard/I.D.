# I.D. — Creative Suite Design

[![CI](https://github.com/Ethan-da-Tech-Wizard/creative-suite-spec/actions/workflows/ci.yml/badge.svg)](https://github.com/Ethan-da-Tech-Wizard/creative-suite-spec/actions/workflows/ci.yml)

Design specifications and a procedural sample generator for a desktop creative-suite concept.

**Status:** Design and supporting tools  
**Built with:** Python and design documents

[Project guide](docs/PROJECT_GUIDE.md) · [Every file explained](docs/FILE_GUIDE.md) · [Licenses and dependencies](docs/LICENSE_REVIEW.md) · [Security policy](SECURITY.md)

## Quick Start

```bash
git clone https://github.com/Ethan-da-Tech-Wizard/creative-suite-spec.git
cd creative-suite-spec
python3 -m unittest discover -s tests -v
```

To synthesize the starter WAV sample library (requires `numpy`; uses `scipy.io.wavfile` if installed or Python's stdlib `wave` module otherwise):

```bash
python3 generate_samples.py --output-dir ./id_app/samples
```

## Verified test & synthesis run

![Verified test suite and procedural WAV generation output](docs/assets/verified-run.png)

## Start here

- [docs/IDE_VISION_SPEC.md](docs/IDE_VISION_SPEC.md) — Documentation: IDE Vision Spec: Next-Generation Script Editor. Covers North Star; Platform Decision; Workspace Layout.
- [generate_samples.py](generate_samples.py) — Python implementation of generate samples. Defines `create_dir`, `save_wav`, `generate_kick`, `generate_snare`, `generate_hihat`, `generate_wub` and 2 more top-level symbols.
- [project.ideas](project.ideas) — Structured project data; top-level fields: `version`, `ide_filename`, `ide_content`, `daw`.

[Detailed setup, usage, and development notes](PROJECT_NOTES.md) preserve the previous project documentation.

## Repository layout

| Path | Role |
| --- | --- |
| [docs/](docs/) | Project documentation, decisions, and reference material (6 tracked entries). |
| [tests/](tests/) | Automated specification and generator test suite. |
| [.github/](.github/) | Least-privilege CI workflow and Dependabot configuration. |

## Scope and current limits

The larger NeonDAW application is maintained in the separate I.D.E.A.S. repository.

## Security

See [SECURITY.md](SECURITY.md) for responsible disclosure instructions.

## License

Original project code retains **MIT** terms in [LICENSE](LICENSE). Third-party libraries, media, data, models, and tools retain their own terms. See the [license review](docs/LICENSE_REVIEW.md) and [dependency inventory](docs/DEPENDENCIES.csv).
