# Berkeley Police Transparency Data Analysis

*Patterns and Relationships in Calls for Service, Police Stops, and Traffic Collisions*

[![Tests](https://github.com/UCB-stat159-f26/final-project-3-team-14/actions/workflows/tests.yml/badge.svg)](https://github.com/UCB-stat159-f26/final-project-3-team-14/actions/workflows/tests.yml)

**Authors:** Yushi Han, Chengjing Yang, Zhecen Zhou, and Joshua Ren<br>
**Affiliation:** University of California, Berkeley<br>
**Project Start Date:** November 17, 2026

## Overview

The Berkeley Police Department (BPD) makes a wide range of police records publicly available, offering an opportunity to better understand local police activity and reported incidents. In this project, we focus on three types of records: calls for service, police stops, and traffic collisions.

The analysis covers temporal variation, spatial distributions, and incident characteristics for each individual dataset. In addition, we investigate the associations between discretionary police stops, calls for service, and traffic collisions.

## Data Sources

The analysis uses the following public datasets from the Berkeley Police
Department [Transparency Hub Data Portal](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/search):

- [Calls for Service (2021 to Current)](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/cfs-stats)
- [Berkeley PD Stop Data (2024 to Current)](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/stop-data)
- [Collision Data (2011 to Current)](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/traffic-safety)

The raw CSV files in `data/raw/` were downloaded on December 2, 2026.
Although BPD updates these datasets over time, all analyses use the
same fixed data snapshots to support reproducibility.

## Research Questions

The analysis addresses eight questions about calls for service, police stops,
traffic collisions, and the relationships among these datasets:

1. Are periods with the highest volume of calls for service also associated
   with the highest proportion of high-priority incidents?
2. How do call outcomes vary across incident types and priority levels?
3. How does discretionary police stop activity vary across different hours and
   days of the week?
4. Do periods with more police stops also have higher proportions of arrests
   and citations?
5. Do traffic collision hotspots coincide with locations that have the highest
   proportions of injury-producing collisions?
6. How are time of day, road user type, and collision characteristics
   associated with injury severity in reported traffic collisions?
7. Are discretionary traffic stops more closely aligned with overall collision
   frequency or injury-producing collision frequency?
8. How is discretionary police stop activity associated with high-priority and
   lower-priority public-initiated calls for service after accounting for
   recurring temporal patterns?


## Repository Structure

The repository separates source data, analysis notebooks, reusable code,
tests, and generated outputs to support a clear and reproducible workflow.

```text
final-project-3-team-14/
├── .gitignore                # Files excluded from version control
├── README.md                 # Project overview and reproduction guide
├── LICENSE                   # License for project source code
├── Makefile                  # Workflow automation
├── environment.yml           # Conda environment specification
├── ai-documentation.txt      # Required AI-use documentation
├── instructions.md           # Assignment requirements
├── data/
│   ├── raw/                  # Downloaded, unmodified BPD CSV files
│   └── processed/            # Generated analysis data
├── notebooks/                # Numbered data, analysis, and narrative notebooks
├── scripts/                  # Reusable Python code
├── tests/                    # Tests for reusable Python code
└── outputs/                  # Generated figures and tables
```

## Reproducibility

Create or update the Conda environment from the project root:

```bash
make env
conda activate stat159-final-project-3
```

Run all notebooks:

```bash
make all
```

`make all` executes the complete analysis pipeline, proceeding through the notebooks in order.

## Testing

Reusable Python code is tested with `pytest`. With the project environment activated, run the following command from the repository root:

```bash
python -m pytest
```

## Collaboration

Team members work on separate branches and merge their changes into
`main` through pull requests. Individual contributions and reflections
are documented in the [Contributions and Reflections notebook](notebooks/10_contributions-and-reflections.ipynb).

## Licensing

Different components of this project are subject to different licenses:

- **Code:** Python scripts and code cells in the notebooks are released
  under the [MIT License](LICENSE).
- **Data:** The original BPD datasets are subject to the data provider's
  applicable terms.
- **Narrative and Figures:** Project-created text, figures, and other
  non-code materials are licensed under the
  [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).
