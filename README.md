# AgriGuide AI

AgriGuide AI is a lightweight agriculture decision-support project that turns soil, climate, and nutrient observations into transparent crop suggestions. It is designed as a portfolio-friendly implementation of an AI-assisted farming helper: simple enough to run locally, structured enough to extend, and explicit about the rules behind each recommendation.

> This tool is educational software, not a replacement for local agronomists, laboratory soil testing, or regional crop advisories.

## Features

- Scores crop suitability from soil texture, season, rainfall, temperature, and pH.
- Summarizes nitrogen, phosphorus, and potassium status using reusable nutrient rules.
- Provides field-care notes for each recommended crop.
- Includes both a Streamlit web dashboard and a command-line interface.
- Keeps the advisory logic modular so new crops or scoring rules can be added without rewriting the UI.
- Ships with tests that verify recommendation ordering and report generation.

## Architecture

```text
AgriGuide AI
├── app.py                  # Streamlit presentation layer
├── agriguide/
│   ├── cli.py              # Terminal interface
│   ├── advisor.py          # Crop scoring and report orchestration
│   ├── knowledge_base.py   # Crop ranges and nutrient thresholds
│   └── models.py           # Shared typed data structures
└── tests/                  # Regression tests for core behavior
```

The project separates input handling from decision logic. The dashboard and CLI both create a `FarmProfile`, pass it to the advisory engine, and render the returned report. Crop facts live in a small knowledge base, while scoring lives in `advisor.py`, making the system easier to test and modify.

## Installation

```bash
git clone <your-repository-url>
cd <your-repository-folder>
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

### Run the web app

```bash
streamlit run app.py
```

Open the local Streamlit URL, enter farm conditions, and submit the form to view crop recommendations with scoring explanations.

### Run the CLI

```bash
python -m agriguide.cli \
  --soil loam \
  --season monsoon \
  --rainfall 950 \
  --temperature 27 \
  --humidity 70 \
  --nitrogen 50 \
  --phosphorus 35 \
  --potassium 120 \
  --ph 6.7
```

### Run tests

```bash
pytest
```

## Screenshots

Add screenshots after deploying or running the app locally:

- `docs/screenshots/dashboard-inputs.png` — farm profile form.
- `docs/screenshots/recommendation-results.png` — ranked crop output.
- `docs/screenshots/cli-report.png` — terminal advisory example.

## Future Improvements

- Add region-specific crop calendars and localized rainfall patterns.
- Support CSV uploads for comparing multiple fields.
- Add optional weather API integration for automatic climate inputs.
- Train and evaluate a model from open agricultural datasets.
- Provide exportable PDF reports for farmers and extension workers.

## Suggested Repository Metadata

- **Repository name:** `agriguide-ai`
- **Description:** Transparent AI-assisted crop recommendations from soil, climate, and nutrient inputs.
- **Topics:** agriculture, ai, crop-recommendation, precision-agriculture, streamlit, python, decision-support, agritech, soil-health, farming, sustainability, data-science, portfolio-project, command-line-tool, recommendation-engine, open-source, machine-learning-ready, climate-smart-agriculture

## Banner Idea

Create a wide banner with a soft green gradient, a minimal crop-field horizon, a small neural-network pattern in the sky, and the title “AgriGuide AI” in clean sans-serif lettering.

## Suggested Incremental Commit Plan

1. `chore: initialize clean project metadata`
2. `feat: add typed farm profile model`
3. `feat: create crop knowledge base`
4. `feat: implement transparent crop scoring engine`
5. `feat: add command-line advisory workflow`
6. `feat: build streamlit recommendation dashboard`
7. `test: cover crop ranking and report generation`
8. `docs: rewrite readme for portfolio presentation`
9. `chore: add license requirements and ignore rules`
