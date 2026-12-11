.PHONY: all env

ENV_NAME = stat159-final-project-3

NOTEBOOKS = \
    notebooks/00_download-and-initial-eda.ipynb \
    notebooks/01_calls-for-service-volume-and-priority.ipynb \
    notebooks/02_calls-for-service-outcomes.ipynb \
    notebooks/03_stop-activity-by-time.ipynb \
    notebooks/04_stop-arrests-and-citations.ipynb \
    notebooks/05_collision-hotspots-and-injury.ipynb \
    notebooks/06_collision-temporal-patterns.ipynb \
    notebooks/07_cross-dataset-spatial-comparison.ipynb \
    notebooks/08_main-narrative.ipynb \
    notebooks/09_contributions-and-reflections.ipynb

all:
	@set -e; \
	for notebook in $(NOTEBOOKS); do \
		echo "Executing $$notebook"; \
		jupyter nbconvert --to notebook --execute --inplace "$$notebook"; \
	done

env:
	conda env update -n $(ENV_NAME) -f environment.yml || conda env create -f environment.yml