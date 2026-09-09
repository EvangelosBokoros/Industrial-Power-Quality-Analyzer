# Development History

## Project origin

The Analyzer originated from a problem I experienced first-hand while working as a field engineer at my former employer.

I was one of the engineers visiting industrial facilities, collecting electrical measurements with Fluke equipment, and then preparing the resulting recorder exports for power-quality analysis and the evaluation of potential energy-efficiency interventions.

Before the engineering interpretation could begin, those exports often required substantial repetitive preparation. The recurring workflow included tasks such as:

- importing recorder CSV files;
- handling differences in delimiter and decimal conventions;
- correcting measurement conventions and polarity;
- applying known measurement multipliers;
- calculating summary statistics;
- creating engineering charts;
- reviewing electrical operating behavior;
- inspecting harmonic behavior when distortion was elevated;
- preparing the final analysis workbook.

The datasets could also be substantial. One historical reference recording used in the portfolio validation produces a workbook containing **6,202 rows and 93 columns**, which illustrates the scale behind what could otherwise become a long manual spreadsheet-processing task.

After repeatedly encountering the same bottleneck, I took the initiative to automate it. I identified the need, conceptualized the Analyzer, designed the processing logic, implemented the application end to end, and evolved it as new field cases appeared.

On larger projects, the manual preparation workflow could consume **dozens of engineering work-hours**. The purpose of the Analyzer was to remove that repetitive work so the engineering team could move much more quickly from field measurements to technical interpretation and intervention decisions.

The application was also packaged as a standalone Windows executable so engineers could use it on ordinary work computers without installing Python or maintaining a development environment.

This repository is an independently maintained professional portfolio presentation of that engineering work. It is not an official software release of my former employer.

---

## Original workflow

Before the Analyzer, the preparation process was largely manual:

```text
Fluke measurement equipment
        ↓
CSV export
        ↓
manual data preparation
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

The Analyzer changed the workflow to:

```text
Fluke measurement equipment
        ↓
CSV export
        ↓
Analyzer
        ↓
analysis-ready Excel workbook
        ↓
engineering analysis
```

The goal was not to replace engineering judgment.

The goal was to automate the repetitive preparation between field measurement and engineering interpretation. On larger projects, this meant replacing work that could otherwise consume dozens of engineering work-hours.

---

## From field problem to software solution

The Analyzer was not created from a predefined software specification handed to me.

The need emerged through first-hand engineering work.

Because I was participating in the measurement and analysis workflow myself, I could see where time was being spent repeatedly without adding engineering value. The same preparation steps were being performed across projects, while the actual value of the work came from interpreting the electrical behavior and deciding what interventions were appropriate.

That led to the core idea:

> Convert the repeatable preparation steps into deterministic software while leaving technical interpretation and engineering decisions with the engineer.

I independently carried that idea through the complete implementation path:

```text
first-hand field workflow
        ↓
recurring bottleneck identified
        ↓
automation opportunity defined
        ↓
processing logic designed
        ↓
working application implemented
        ↓
standalone executable packaged
        ↓
used in the engineering workflow
        ↓
new field cases incorporated
```

This problem-to-solution path is the central development story of the project.

---

## Initial professional implementation

The first working generations established the core automated workflow.

Capabilities included:

- CSV ingestion;
- support for comma and semicolon input formats;
- electrical-measurement preparation;
- Max / Min / Average calculations;
- Excel workbook generation;
- standard electrical time-series charts;
- power-factor analysis;
- voltage and current analysis;
- reactive-power handling;
- negative-measurement polarity handling;
- conditional harmonic diagnostics;
- Windows file-selection and save dialogs;
- standalone Windows executable distribution.

The program was designed around the structure of real exported electrical measurements rather than around a generic demonstration dataset.

Just as importantly, it was designed for engineers rather than developers: select the measurement file, choose where to save the workbook, and continue with the technical analysis.

---

## Measurement polarity handling

One practical field issue involved measurement recordings whose active-power direction could appear negative because of the measurement setup.

The application therefore included logic to identify the relevant negative-mean-kW case and produce analysis quantities using the required absolute-value handling.

The associated workflow also covers:

- PF absolute-value handling;
- DPF absolute-value handling;
- absolute reactive-power representation.

This eliminated another manual correction step during analysis preparation.

---

## Conditional harmonic analysis

The Analyzer includes domain-specific behavior based on current total harmonic distortion.

The detailed harmonic-analysis branch is triggered when:

```text
average A %THD RMS > 10%
```

When average current THD remains at or below the threshold, the application generates the standard chart set.

When the threshold is exceeded, the workbook additionally contains detailed harmonic-current plots.

This translates an engineering screening rule directly into application behavior rather than requiring the engineer to manually decide which additional plots to construct.

---

## Field-driven multiplier support

A later operational case involved recorder exports whose electrical quantities needed to be scaled by a known measurement multiplier.

Previously, the engineer could need to remember the recording factor and apply it manually.

The Analyzer was extended to recognize the multiplier directly from the filename convention.

Examples include:

```text
measurement_X2.csv
measurement_X4.csv
measurement_X10.csv
```

The detected multiplier is then automatically applied to the intended electrical quantities.

This feature is representative of how the application evolved: a new field case exposed another repetitive or error-prone manual step, and that step was incorporated into the software.

---

## Multiplier and harmonic-analysis consolidation

Intermediate versions brought the multiplier workflow together with the existing standard and harmonic-analysis behavior.

The Analyzer therefore supported both:

- automatic measurement scaling; and
- conditional detailed harmonic analysis.

The application could consequently process a scaled recording and still apply the same engineering-analysis rules to the corrected measurements.

---

## Input-robustness iteration

Additional real-world input cases led to a broader robustness pass.

The active professional implementation introduced:

- stronger delimiter detection;
- comma and period decimal handling;
- non-destructive CSV parsing;
- normalized column headers;
- safer numeric conversion;
- protection when optional measurement columns are absent;
- case-insensitive multiplier detection;
- decimal multiplier support.

Multiplier handling therefore expanded beyond integer cases to examples such as:

```text
X1.6
X4,5
```

Earlier implementations could normalize some semicolon-delimited files through preprocessing.

The later implementation instead interprets the original file using the appropriate delimiter and decimal convention without rewriting the source CSV.

---

## Standalone Windows distribution

The application was packaged as a Windows executable so that its intended users did not need to interact with Python.

The engineer-facing workflow remained deliberately simple:

```text
launch Analyzer.exe
        ↓
select CSV file
        ↓
automatic processing
        ↓
choose Excel save location
        ↓
open analysis workbook
```

This was an important part of the design.

The intended user was an engineer performing field analysis, not a Python developer. Packaging the tool as an executable turned the automation from a personal script into something that could fit naturally into the existing engineering workflow.

---

## Public portfolio refactor

For public portfolio presentation, the active working implementation was reorganized into smaller testable modules.

The purpose of the refactor was code clarity and validation.

It was not intended to redesign the engineering rules or change the observable analysis behavior.

The refactored architecture separates the main responsibilities into:

```text
parser
    ↓
CSV format handling and multiplier extraction

transformations
    ↓
measurement scaling and correction

analysis
    ↓
engineering statistics and decision logic

reporting
    ↓
Excel workbook generation and charts

service
    ↓
headless end-to-end processing

app
    ↓
Windows file-dialog workflow
```

The top-level:

```text
Analyzer.py
```

remains the normal application entry point.

---

## Automated testing

The public implementation includes a focused automated test suite covering the application's important processing rules and known edge cases.

The suite currently contains:

```text
32 automated tests
```

Coverage includes:

- delimiter handling;
- decimal conventions;
- multiplier extraction;
- integer and decimal multipliers;
- polarity handling;
- reactive-power handling;
- missing optional columns;
- statistics generation;
- standard chart generation;
- high-THD harmonic chart generation;
- workbook formatting;
- complete CSV-to-XLSX processing.

---

## Original-executable parity validation

Because the original Analyzer already represented working professional behavior, the portfolio refactor was treated as a compatibility exercise.

The new modular implementation was therefore compared directly with the original professional Windows executable.

Three parity exercises were completed.

### Historical private reference case

```text
PARITY CHECK: PASSED
worksheet: 6202 rows x 93 columns
cell values: identical
charts: 7 with identical titles and anchors
```

This historical case also provides a concrete example of the scale of the measurement data that the application was designed to process.

The private industrial measurement file is not included in the public repository.

### Standard public synthetic scenario

```text
PARITY CHECK: PASSED
worksheet: 185 rows x 96 columns
cell values: identical
charts: 7 with identical titles and anchors
```

### High-THD + X2 public synthetic scenario

```text
PARITY CHECK: PASSED
worksheet: 185 rows x 93 columns
cell values: identical
charts: 23 with identical titles and anchors
```

All three comparisons passed.

Detailed validation evidence is documented in:

[`VALIDATION.md`](VALIDATION.md)

---

## Final rebuilt-executable validation

After the public implementation and Windows build were finalized, the rebuilt `Analyzer.exe` was also exercised against both public synthetic scenarios.

The workbooks produced by the final executable were compared with the validated public reference outputs.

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

This provides an additional release-level check that the standalone Windows build preserves the validated public behavior for both demonstration paths.

---

## Public demonstration scenarios

The repository includes two fully synthetic input datasets so the application can be demonstrated without publishing private industrial measurements.

### Standard scenario

```text
examples/standard_measurement.csv
```

Demonstrates:

- standard comma-delimited processing;
- no filename multiplier;
- negative-power polarity handling;
- PF / DPF correction behavior;
- reactive-power handling;
- normal statistical analysis;
- average current THD below 10%;
- seven standard charts.

The corresponding generated workbook is:

```text
examples/standard_analysis_output.xlsx
```

---

### High-THD multiplier scenario

```text
examples/high_thd_measurement_X2.csv
```

Demonstrates:

- semicolon-delimited input;
- decimal-comma parsing;
- automatic `X2` multiplier detection;
- measurement scaling;
- positive-power processing;
- average current THD above 10%;
- seven standard charts;
- sixteen additional harmonic charts.

The corresponding generated workbook is:

```text
examples/high_thd_analysis_output.xlsx
```

---

## Development pattern

The project's evolution reflects a field-driven software-development process:

```text
first-hand field-engineering workflow
        ↓
repetitive bottleneck identified
        ↓
software solution conceptualized
        ↓
working automation implemented
        ↓
standalone engineer-facing application
        ↓
real field usage
        ↓
new measurement cases
        ↓
additional rules and safeguards
        ↓
input-robustness improvements
        ↓
modular public refactor
        ↓
32 automated tests
        ↓
original-executable parity validation
        ↓
final rebuilt-executable validation
```

The application did not evolve through arbitrary feature additions.

Its major changes were driven by recurring tasks and new measurement cases encountered in the engineering workflow.

---

## Engineering significance

This project demonstrates a different type of engineering work from a large web platform or machine-learning service.

Its value is not only in the implementation. It demonstrates the ability to recognize an operational problem through first-hand domain experience, take initiative without waiting for a predefined software requirement, and carry a solution from concept to a tool that other engineers could use.

The project demonstrates the ability to:

- combine field-engineering experience with software problem solving;
- identify repetitive manual work and define an automation opportunity;
- independently conceptualize and implement a solution end to end;
- automate engineering preparation tasks at meaningful data scale;
- encode domain rules into deterministic software behavior;
- handle imperfect real-world measurement exports;
- automate reporting and visualization;
- design around an existing engineering workflow rather than forcing users into a developer workflow;
- support non-developer users;
- package Python software as a standalone Windows application;
- evolve software in response to actual usage cases;
- refactor an existing working application without intentionally changing its behavior;
- validate compatibility through automated tests and direct executable-level parity comparisons.

The resulting tool reduces preparation work while leaving technical interpretation and intervention decisions with the engineer.

On larger projects, that means automating a preparation workload that could otherwise consume **dozens of engineering work-hours**.
