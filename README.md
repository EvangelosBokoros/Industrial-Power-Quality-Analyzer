# Industrial Power Quality Analyzer

**A Windows-ready engineering automation tool I independently conceived and developed to transform electrical measurement exports into analysis-ready Excel workbooks.**

The Analyzer originated from a problem I experienced first-hand while working as a field engineer at my former employer. I was one of the engineers visiting industrial facilities, collecting electrical measurements with Fluke equipment, and then preparing those recordings for power-quality analysis and the evaluation of potential energy-efficiency interventions.

That preparation involved repetitive manual work: interpreting and cleaning recorder exports, applying measurement corrections and scaling factors, calculating engineering summaries, building charts, and preparing additional harmonic analysis when required. The datasets could also be substantial; one historical reference recording used in this portfolio validation produces a workbook containing **6,202 rows and 93 columns**.

After repeatedly encountering the same bottleneck, I took the initiative to turn the workflow into software. I identified the need, conceptualized the Analyzer, designed the processing logic, implemented the application end to end, and packaged it as a standalone Windows executable so engineers could use it without Python or a development environment.

On larger projects, the manual preparation workflow could consume **dozens of engineering work-hours**. Automating it allowed the engineering team to move much more quickly from field measurements to technical interpretation and intervention decisions.

The Analyzer turns that workflow into a repeatable application:

```text
Fluke measurement export
        ↓
CSV input
        ↓
automatic parsing and corrections
        ↓
engineering statistics
        ↓
power-quality charts
        ↓
conditional harmonic diagnostics
        ↓
analysis-ready Excel workbook
```

This repository is an independently maintained professional portfolio presentation of that work. It is not an official software release of my former employer.

---

## At a glance

| Area | Evidence |
|---|---|
| Origin | Conceived from first-hand field-engineering experience |
| Ownership | Independently conceptualized, designed, implemented, packaged, and iterated |
| Operational impact | Replaced preparation work that could consume dozens of engineering work-hours on larger projects |
| Historical workload scale | Reference validation workbook: 6,202 rows × 93 columns |
| Engineering workflow | Automates preparation of electrical-measurement exports |
| Input handling | Comma/semicolon delimiters and decimal-point/decimal-comma formats |
| Measurement corrections | Multiplier handling, polarity handling, absolute reactive power |
| Statistics | Max / Min / Average engineering summaries |
| Standard analysis | 7 time-series charts |
| Conditional diagnostics | 16 additional harmonic charts when average current THD exceeds 10% |
| Distribution | Standalone Windows executable; release asset distributed separately from source |
| Public examples | 2 fully synthetic measurement scenarios |
| Automated validation | 32 tests |
| Original-executable parity | 3 direct comparison exercises passed |
| Final rebuilt-executable validation | Both public scenarios reproduced the validated workbook outputs |
| Public refactor | Modular parser, transformations, analysis, reporting, service, and GUI layers |

---

# The engineering problem

The Analyzer was created from a workflow I performed myself as a field engineer.

During industrial site work, I collected electrical measurements using Fluke recording equipment and then worked with the downstream preparation and analysis of those recordings. Repeated projects exposed the same bottleneck: before the engineering study could begin, substantial measurement exports had to be transformed into an analysis-ready form.

A historical reference recording used in this repository's validation produces a workbook with **6,202 rows and 93 columns**, illustrating the scale behind what would otherwise be a repetitive spreadsheet-processing task.

The preparation could involve:

- opening and interpreting the recorder CSV;
- dealing with different delimiter and decimal conventions;
- applying known measurement multipliers;
- correcting measurement polarity;
- calculating Max / Min / Average values;
- preparing power, voltage, current, and power-factor charts;
- reviewing current total harmonic distortion;
- creating additional harmonic plots when distortion was elevated;
- saving the prepared analysis in Excel.

These steps were necessary, but they were repetitive and could consume dozens of engineering work-hours on larger projects.

Rather than accepting that as part of the normal workflow, I took the initiative to automate it. The Analyzer was not built from a pre-existing software specification; it grew from a need I identified through first-hand engineering work.

---

# Before and after

## Before

```text
Fluke recorder
      ↓
CSV export
      ↓
manual cleanup
      ↓
manual corrections / scaling
      ↓
manual statistics
      ↓
manual charts
      ↓
manual harmonic review
      ↓
engineering analysis
```

## With Analyzer

```text
Fluke recorder
      ↓
CSV export
      ↓
Analyzer
      ↓
analysis-ready Excel workbook
      ↓
engineering analysis
```

The purpose of the application is not to replace engineering judgment.

It removes repetitive preparation work so the engineer can move faster to interpretation and intervention decisions.

---

# User workflow

The application was intentionally designed for non-developer use.

1. Launch the application.
2. Select the recorder CSV.
3. The Analyzer parses and processes the measurements.
4. Choose where to save the Excel workbook.
5. Open the generated analysis.

## Select a measurement file

![Select CSV](assets/select-csv.png)

## Save the generated workbook

![Save workbook](assets/save-workbook.png)

The same workflow is available from the Python entry point during development:

```powershell
python .\Analyzer.py
```

---

# Core capabilities

## CSV format handling

The Analyzer supports the two export conventions encountered in the workflow:

- comma-delimited CSV files;
- semicolon-delimited CSV files.

It also handles the corresponding numeric conventions:

- decimal point;
- decimal comma.

The current implementation interprets the source file directly rather than rewriting it during preprocessing.

---

## Automatic measurement multiplier handling

Some recordings require a known multiplier to be applied to selected electrical quantities.

The application detects this from a trailing filename convention such as:

```text
measurement_X2.csv
measurement_X4.csv
measurement_X10.csv
measurement_X1.6.csv
measurement_X4,5.csv
```

Example:

```text
high_thd_measurement_X2.csv
```

produces:

```text
Multiplier detected in file name: 2.0
```

The detected factor is applied automatically to the intended measurement fields.

This removes the need for the engineer to remember and manually apply the recording factor before analysis.

---

## Measurement polarity handling

A practical field case involved recordings where active power could appear negative because of the measurement setup.

When the defined negative-mean-kW condition is present, the Analyzer applies the required absolute-value handling for the engineering output.

The associated processing includes:

- active-power polarity handling;
- PF absolute-value handling;
- DPF absolute-value handling;
- absolute reactive-power representation.

This converts another manual correction step into deterministic application behavior.

---

## Engineering statistics

For the available supported measurements, the generated workbook includes:

```text
Max
Min
Average
```

The statistics are generated only for measurements that are actually present in the input.

This allows the application to tolerate recorder exports that do not contain every optional measurement column.

---

## Standard charts

The normal analysis path generates seven standard time-series charts for the available core quantities.

Typical outputs include:

- active power;
- absolute reactive power;
- power factor;
- current;
- displacement power factor;
- voltage;
- voltage total harmonic distortion.

A public standard-case output is included in:

```text
examples/standard_analysis_output.xlsx
```

---

# Conditional harmonic analysis

The Analyzer contains an engineering screening rule based on average current total harmonic distortion.

The detailed harmonic-analysis branch is triggered when:

```text
average A %THD RMS > 10%
```

When the average remains at or below 10%, the application produces the normal seven-chart analysis.

When the average exceeds 10%, the Analyzer generates the seven standard charts plus sixteen additional harmonic-current charts.

## Standard case

The synthetic standard scenario has average current THD of approximately:

```text
4.21%
```

The result is highlighted in green and the standard analysis path is used.

![Standard analysis](assets/standard-analysis.png)

## High-THD case

The synthetic high-THD scenario has average current THD of approximately:

```text
14.54%
```

The result is highlighted in red and the detailed harmonic-analysis branch is activated.

![High THD analysis](assets/high-thd-analysis.png)

Additional harmonic diagnostics are then generated automatically.

![Harmonic analysis](assets/harmonic-analysis.png)

This is an example of domain logic being translated directly into software behavior: the application changes the generated analysis based on an engineering condition rather than requiring the engineer to build the additional plots manually.

---

# Public demonstration scenarios

The repository contains two fully synthetic measurement scenarios.

No customer or factory measurement data is included.

## 1. Standard operating scenario

Input:

```text
examples/standard_measurement.csv
```

Generated output:

```text
examples/standard_analysis_output.xlsx
```

This scenario demonstrates:

- comma-delimited input;
- no filename multiplier;
- negative-power polarity handling;
- PF / DPF handling;
- absolute reactive-power handling;
- Max / Min / Average statistics;
- current THD below 10%;
- seven standard charts.

---

## 2. High-THD + X2 multiplier scenario

Input:

```text
examples/high_thd_measurement_X2.csv
```

Generated output:

```text
examples/high_thd_analysis_output.xlsx
```

This scenario demonstrates:

- semicolon-delimited input;
- decimal-comma numeric parsing;
- automatic `X2` multiplier detection;
- measurement scaling;
- positive-power processing;
- current THD above 10%;
- seven standard charts;
- sixteen additional harmonic charts.

For more detail, see [`examples/README.md`](examples/README.md).

---

# Architecture

The original professional implementation was a working engineer-facing application.

For public portfolio presentation, the active implementation was reorganized into smaller testable modules while preserving the intended observable behavior.

```text
Analyzer.py
    ↓
app
    ↓
service
    ↓
┌───────────────┬─────────────────┬──────────────┬──────────────┐
│ parser        │ transformations │ analysis     │ reporting    │
│               │                 │              │              │
│ CSV handling  │ scaling         │ statistics   │ Excel output │
│ decimal rules │ polarity        │ THD logic    │ charts       │
│ multiplier    │ corrections     │              │ formatting   │
└───────────────┴─────────────────┴──────────────┴──────────────┘
```

## Module responsibilities

### `src/power_quality_analyzer/parser.py`

Handles:

- delimiter detection;
- decimal convention;
- measurement CSV loading;
- filename multiplier extraction.

### `src/power_quality_analyzer/transformations.py`

Handles:

- multiplier application;
- polarity correction;
- reactive-power handling.

### `src/power_quality_analyzer/analysis.py`

Handles:

- engineering statistics;
- summary ordering;
- harmonic-analysis decision logic.

### `src/power_quality_analyzer/reporting.py`

Handles:

- Excel workbook generation;
- summary formatting;
- standard charts;
- detailed harmonic charts.

### `src/power_quality_analyzer/service.py`

Provides the headless end-to-end processing path used by both the GUI and automated tests.

### `src/power_quality_analyzer/app.py`

Implements the engineer-facing Windows file-selection and save workflow.

### `Analyzer.py`

Remains the normal application entry point.

---

# Validation

The public refactor was treated as a compatibility exercise.

The objective was not to redesign the engineering logic. It was to make the code easier to understand and test while preserving the behavior of the original working application.

## Automated tests

The current test suite reports:

```text
32 passed
```

The tests cover:

- comma and semicolon input;
- decimal-point and decimal-comma parsing;
- multiplier detection;
- integer multipliers;
- decimal multipliers;
- case-insensitive multiplier handling;
- multiplier application scope;
- negative-power handling;
- PF / DPF handling;
- absolute reactive power;
- missing optional columns;
- statistics;
- standard charts;
- the exact `A %THD RMS > 10%` rule;
- detailed harmonic charts;
- workbook formatting;
- end-to-end CSV-to-XLSX processing.

---

## Original-executable parity

The refactored implementation was also compared directly with the original professional Windows executable.

The comparison checks:

- worksheet dimensions;
- worksheet cell values;
- chart count;
- chart titles;
- chart anchors.

Three parity exercises were completed.

### Historical private reference case

```text
PARITY CHECK: PASSED
worksheet: 6202 rows x 93 columns
cell values: identical
charts: 7 with identical titles and anchors
```

The private measurement file is not included in this repository.

### Standard public scenario

```text
PARITY CHECK: PASSED
worksheet: 185 rows x 96 columns
cell values: identical
charts: 7 with identical titles and anchors
```

### High-THD + X2 public scenario

```text
PARITY CHECK: PASSED
worksheet: 185 rows x 93 columns
cell values: identical
charts: 23 with identical titles and anchors
```

## Final rebuilt-executable validation

After the public source, documentation, examples, and Windows packaging were finalized, the rebuilt `Analyzer.exe` was run against both public synthetic scenarios.

Its generated workbooks were then compared with the validated public reference workbooks.

### Final executable — standard scenario

```text
PARITY CHECK: PASSED
worksheet: 185 rows x 96 columns
cell values: identical
charts: 7 with identical titles and anchors
```

### Final executable — high-THD + X2 scenario

```text
PARITY CHECK: PASSED
worksheet: 185 rows x 93 columns
cell values: identical
charts: 23 with identical titles and anchors
```

This confirms that the standalone Windows build used for the release preserves the validated behavior of the public source implementation for both demonstration paths.

Detailed validation evidence is available in:

[`docs/VALIDATION.md`](docs/VALIDATION.md)

---

# Development history

The application evolved through field-driven requirements rather than arbitrary feature additions.

The main progression was:

```text
manual engineering preparation
        ↓
working CSV-to-Excel automation
        ↓
statistics and charts
        ↓
measurement polarity handling
        ↓
conditional harmonic diagnostics
        ↓
standalone Windows executable
        ↓
filename-based multiplier handling
        ↓
decimal multiplier support
        ↓
stronger delimiter / decimal handling
        ↓
non-destructive parsing
        ↓
missing-column protection
        ↓
modular public refactor
        ↓
32 automated tests
        ↓
original-executable parity validation
```

The detailed chronology is documented in:

[`docs/DEVELOPMENT_HISTORY.md`](docs/DEVELOPMENT_HISTORY.md)

---

# Running from source

## Requirements

Recommended environment:

```text
Python 3.12
Windows
```

Create a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install runtime dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run the application:

```powershell
python .\Analyzer.py
```

The Windows file dialog will ask you to select a CSV and then choose where to save the generated Excel workbook.

---

# Running the tests

Install development dependencies:

```powershell
python -m pip install -r requirements-dev.txt
```

Run:

```powershell
python -m pytest
```

Expected validated result:

```text
32 passed
```

---

# Workbook parity utility

The repository also includes:

```text
scripts/verify_workbook_parity.py
```

It can compare two Analyzer-generated workbooks for:

- worksheet dimensions;
- cell values;
- chart count;
- chart titles;
- chart anchors.

Example:

```powershell
python .\scripts\verify_workbook_parity.py `
    ".\reference.xlsx" `
    ".\candidate.xlsx"
```

This utility was used during the portfolio refactor to compare output from the original executable with output from the reorganized implementation.

---

# Building the Windows executable

The project includes a PyInstaller specification file:

```text
Analyzer.spec
```

After installing the development requirements, build with:

```powershell
pyinstaller .\Analyzer.spec --clean --noconfirm
```

The generated executable is written under:

```text
dist/
```

The standalone Windows executable is distributed through the GitHub Releases page rather than committed directly into the source tree.

---

# Repository structure

```text
Industrial-Power-Quality-Analyzer/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── assets/
│   ├── talos.ico
│   ├── select-csv.png
│   ├── save-workbook.png
│   ├── standard-analysis.png
│   ├── high-thd-analysis.png
│   └── harmonic-analysis.png
│
├── docs/
│   ├── DEVELOPMENT_HISTORY.md
│   └── VALIDATION.md
│
├── examples/
│   ├── README.md
│   ├── standard_measurement.csv
│   ├── standard_analysis_output.xlsx
│   ├── high_thd_measurement_X2.csv
│   └── high_thd_analysis_output.xlsx
│
├── scripts/
│   └── verify_workbook_parity.py
│
├── src/
│   └── power_quality_analyzer/
│       ├── __init__.py
│       ├── analysis.py
│       ├── app.py
│       ├── constants.py
│       ├── parser.py
│       ├── reporting.py
│       ├── service.py
│       └── transformations.py
│
├── tests/
├── Analyzer.py
├── Analyzer.spec
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
└── .gitignore
```

---

# Data and privacy boundary

The public repository does **not** include:

- customer measurement datasets;
- factory-identifying measurement files;
- private industrial workbooks;
- internal company communications;
- credentials;
- private local build artifacts.

The example measurement files are synthetic and exist specifically to demonstrate the public application without exposing real industrial measurements.

---

# Professional context and ownership

The original Analyzer was independently conceived and developed by me end to end during my work for my former employer.

I was not approaching the workflow only as a software developer looking from the outside. I was one of the field engineers performing the work, which meant I experienced the repetitive preparation problem directly and could identify where automation would create the most value.

My contribution covered the complete path from problem identification to usable application:

- performing the underlying field-engineering workflow myself;
- identifying the recurring preparation bottleneck;
- conceptualizing the software solution and defining its behavior;
- implementing the CSV-to-Excel automation;
- translating engineering rules into deterministic application logic;
- handling measurement and export edge cases;
- adding multiplier automation when new field cases appeared;
- packaging the tool as a standalone Windows executable for non-developer users;
- iterating on the application as the workflow evolved.

On larger projects, this automation removed a preparation workload that could otherwise consume dozens of engineering work-hours.

For public portfolio presentation, I later reorganized the active implementation into testable modules, added automated tests and synthetic demonstration scenarios, and validated the refactor directly against the original professional executable.

The portfolio repository is independently maintained and is not presented as an official software release of my former employer.

---

# What this project demonstrates

This project is intentionally different from a web application or machine-learning service.

Its engineering value is not only in the code. It demonstrates the ability to recognize a costly workflow problem from first-hand domain experience, take initiative without waiting for a predefined software requirement, and carry the solution through to a tool that other engineers could actually use.

It demonstrates the ability to:

- combine field-engineering experience with software problem solving;
- identify a recurring operational bottleneck and define an automation opportunity;
- independently conceptualize and deliver a solution end to end;
- automate engineering preparation tasks at meaningful data scale;
- handle imperfect real-world field-data exports;
- encode domain rules into deterministic software behavior;
- build Excel-based engineering outputs that fit the users' existing workflow;
- design for non-developer users;
- package Python as a standalone Windows application;
- evolve software in response to real usage cases;
- refactor an existing working application without intentionally changing its behavior;
- validate compatibility through automated tests and executable-level parity checks.

The result is a focused engineering tool with measurable operational value: field measurements go in, an analysis-ready workbook comes out, and repetitive preparation that could consume dozens of engineering work-hours is automated.

---

# Release package

The public portfolio release includes:

- the independently maintained source implementation;
- modularized processing code;
- 32 automated tests;
- two fully synthetic public scenarios;
- generated example workbooks;
- three direct parity comparisons against the original professional executable;
- final rebuilt-executable parity checks for both public scenarios;
- recruiter-facing screenshots;
- PyInstaller build configuration;
- a GitHub Actions test workflow;
- a standalone Windows `Analyzer.exe` distributed as a GitHub Release asset.

The executable is kept out of the source tree so the repository remains focused on reviewable code, tests, examples, and documentation.
