# Berkeley Police Transparency Data Analysis

*Patterns and Relationships in Calls for Service, Police Stops, and Traffic Collisions*

[![Tests](https://github.com/UCB-stat159-f26/final-project-3-team-14/actions/workflows/tests.yml/badge.svg)](https://github.com/UCB-stat159-f26/final-project-3-team-14/actions/workflows/tests.yml) [![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-3-team-14/main) [![Website](https://img.shields.io/badge/Website-GitHub%20Pages-8250DF?logo=githubpages&logoColor=white)](https://ucb-stat159-f26.github.io/final-project-3-team-14/)

**Authors:** Yushi Han, Chengjing Yang, Zhecen Zhou, and Joshua Ren<br>
**Affiliation:** University of California, Berkeley<br>
**Course:** STAT 159/259 Reproducible and Collaborative Statistical Data Science<br>
**Project Start Date:** November 17, 2026

## Overview

The Berkeley Police Department (BPD) makes a wide range of police records publicly available, offering an opportunity to better understand local police activity and reported incidents. In this project, we focus on three types of records: calls for service, police stops, and traffic collisions.

The analysis covers temporal variation, spatial distributions, and incident characteristics for each individual dataset. In addition, we investigate the associations between discretionary police stops, calls for service, and traffic collisions. Results, figures, and interpretations from all seven research questions are available on the [project website](https://ucb-stat159-f26.github.io/final-project-3-team-14/).

## Data Sources

The analysis uses the following public datasets from the Berkeley Police
Department [Transparency Hub Data Portal](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/search):

- [Calls for Service (2021 to Current)](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/cfs-stats)
- [Berkeley PD Stop Data (2024 to Current)](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/stop-data)
- [Collision Data (2011 to Current)](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/traffic-safety)

The raw CSV files in `data/raw/` were downloaded on December 2, 2026.
Although BPD updates these datasets over time, all analyses use the
same fixed data snapshots to support reproducibility.

The cross-dataset spatial analysis also uses the City of Berkeley
boundary and 2020 ZIP Code Tabulation Areas (ZCTAs) obtained from
the [U.S. Census Bureau TIGERweb](https://tigerweb.geo.census.gov/tigerweb/).
The geographic data snapshots are stored alongside the BPD datasets
in `data/raw/`.

## Research Questions

The analysis addresses seven questions about calls for service, police stops,
traffic collisions, and the relationships among these datasets:

1. Do periods with more calls for service also have higher proportions of
   high-priority incidents?
2. How do call outcomes vary across incident types and priority levels?
3. How does discretionary police stop activity vary by hour of day and day of
   week?
4. Do periods with more discretionary police stops also have higher arrest and
   citation rates?
5. Do collision hotspots also have the highest injury proportions?
6. Do periods with more traffic collisions also have higher injury proportions?
7. How do the spatial distributions of discretionary police stops,
   public-initiated calls for service, and traffic collisions compare across
   Berkeley?

## Key Findings

| Research Question | Main Finding |
| :--- | :--- |
| **Q1. Call Volume and Priority** | Higher daily call volume is associated with a lower share of high-priority incidents (Pearson r = −0.348). |
| **Q2. Call Outcomes** | Recorded dispositions vary by incident type and priority. For audible alarms, "Building Secure and Tight" accounts for about 53% of lower-priority incidents with a recorded disposition, compared with 15% of high-priority incidents. |
| **Q3. Stop Activity** | All five of the busiest day–hour slots occur on Wednesdays. |
| **Q4. Arrest and Citation Rates** | Stop volume is more strongly associated with citation rates (Spearman ρ = 0.538) than arrest rates (ρ = 0.187). |
| **Q5. Collision Hotspots** | Collision hotspots do not necessarily have the highest injury proportions (Spearman ρ = −0.0416). |
| **Q6. Temporal Collision Patterns** | Collision frequency and injury proportion are positively associated at the hourly level (Spearman ρ = 0.666), but the association is weaker when grouping by both hour and day of week (ρ = 0.159). |
| **Q7. Cross-dataset Analysis** | The three event types show strong spatial alignment across ZIP codes (pairwise Spearman ρ = 0.85–0.95), with ZIP 94704 accounting for the largest share in all three datasets. |

For detailed methodology, visualizations, and interpretations, see [Main Narrative](notebooks/08_main-narrative.ipynb)

## Repository Structure

The repository separates source data, analysis notebooks, reusable code,
tests, and generated outputs to support a clear and reproducible workflow.

```text
final-project-3-team-14/
├── .github/
│   └── workflows/            # Automated tests and website deployment
├── data/
│   ├── raw/                  # Original BPD and geographic data snapshots
│   └── processed/            # Processed analysis datasets
├── notebooks/                # Data acquisition, analysis, and narrative notebooks
├── outputs/                  # Generated figures and summary results
├── scripts/                  # Reusable Python and R functions
├── tests/                    # Python and R unit tests
├── website/
│   ├── analysis/             # Analysis pages and page-specific styles
│   ├── _overview.qmd         # Homepage content
│   ├── about.qmd             # Team contributions and reflections
│   └── styles.css            # Shared website styling
├── .gitignore                # Files excluded from version control
├── _quarto.yml               # Quarto website configuration
├── ai-documentation.txt      # AI-use documentation
├── environment.yml           # Conda environment specification
├── index.qmd                 # Website entry point
├── instructions.md           # Assignment requirements
├── LICENSE                   # Software license
├── Makefile                  # Workflow automation
└── README.md                 # Project overview and reproduction guide
```

## Reproducibility

The project uses both Python and R within a shared Conda environment. Create or update the Conda environment from the project root:

```bash
make env
conda activate stat159-final-project-3
```

Run all notebooks:

```bash
make all
```

`make all` executes the complete analysis pipeline, proceeding through the notebooks in order. Each notebook is executed independently using its own Python or R kernel.

Alternatively, use the Binder badge above to launch an interactive Jupyter
environment from the `main` branch.

To render the project website, run the following command from the repository
root. The rendered files are written to `website/_site/`.

```bash
quarto render
```

GitHub Actions automatically renders and deploys the website whenever updates reach `main`.

## Testing

Reusable Python code is tested with `pytest`, and R functions are tested using a dedicated R test script. With the project environment activated, run the following commands from the repository root:

```bash
python -m pytest
Rscript tests/test_stop_analysis.R
```

GitHub Actions automatically runs both Python and R tests on pushes and pull requests.

## Collaboration

Team members work on separate branches and merge their changes into
`main` through pull requests. The `main` branch is protected against
direct pushes. It requires one approving review and passing
automated tests before merging pull requests.

Individual contributions and reflections are documented in the
[Contributions and Reflections notebook](notebooks/09_contributions-and-reflections.ipynb).

## Licensing

Different components of this project are subject to different licenses:

- **Code:** Python and R scripts and code cells in the notebooks are released
  under the [MIT License](LICENSE).
- **Data:** The original BPD records and U.S. Census Bureau geographic
  data remain subject to their respective source terms.
- **Narrative and Figures:** Project-created text, figures, and other
  non-code materials are licensed under the
  [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).