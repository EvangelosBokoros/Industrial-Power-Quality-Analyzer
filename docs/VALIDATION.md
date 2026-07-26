# Validation

## Validation objective

The public portfolio implementation was created by reorganizing the original working Analyzer into testable Python modules while preserving its observable engineering behavior.

Validation therefore focuses on two questions:

1. Does the refactored implementation satisfy the defined processing rules?
2. Does it reproduce the output of the original professional Windows executable for representative inputs?

The validation evidence combines automated tests with direct workbook-parity comparisons against the original executable.

---

## Automated test suite

The current test suite contains **32 automated tests**.

Validated behaviors include:

- comma-delimited CSV parsing;
- semicolon-delimited CSV parsing;
- decimal-comma numeric parsing;
- header normalization;
- operation without a filename multiplier;
- integer filename multipliers such as `X4`;
- decimal filename multipliers such as `X1.6`;
- comma-decimal filename multipliers such as `X4,5`;
- case-insensitive multiplier detection;
- application of multipliers only to the intended electrical quantities;
- negative-mean-kW polarity handling;
- associated PF and DPF absolute-value handling;
- absolute reactive-power handling;
- missing optional measurement columns;
- Max / Min / Average calculations;
- deterministic summary-column ordering;
- the exact `A %THD RMS > 10%` detailed-harmonic-analysis threshold;
- standard chart generation;
- conditional harmonic-chart generation;
- workbook formatting;
- end-to-end CSV-to-XLSX processing.

Current validated local result:

```text
32 passed
```

---

## Original executable reference

The refactored portfolio implementation was compared directly with the original professional `Analyzer.exe`.

The executable represents the working Windows application from which the portfolio refactor was derived.

The original application was developed for engineer-facing use and packaged as a standalone Windows executable so that it could run without requiring Python or a development environment on the user's machine.

The parity process compares:

- worksheet dimensions;
- worksheet cell values;
- chart count;
- chart titles;
- chart anchors and placement.

This provides direct evidence that reorganizing the implementation into testable modules did not change the tested output behavior.

---

## Historical real-reference parity check

A private historical electrical-measurement CSV was processed independently by:

1. the original professional Windows executable; and
2. the refactored implementation.

The private measurement file and resulting workbooks are deliberately excluded from this public repository.

Result:

```text
PARITY CHECK: PASSED
worksheet: 6202 rows x 93 columns
cell values: identical
charts: 7 with identical titles and anchors
```

This comparison provided a large-record compatibility check against the historical professional workflow.

---

## Public synthetic validation scenarios

To make the repository reproducible without exposing private industrial measurements, two fully synthetic measurement scenarios are included under `examples/`.

The synthetic files preserve the type of measurement structure required by the application while containing no customer or factory measurement data.

They were deliberately designed to exercise different processing branches.

---

## Scenario 1 — standard operating case

Input:

```text
examples/standard_measurement.csv
```

Generated workbook:

```text
examples/standard_analysis_output.xlsx
```

This scenario exercises:

- comma-delimited CSV ingestion;
- operation without a filename multiplier;
- negative mean active power;
- polarity correction;
- associated PF and DPF absolute-value handling;
- absolute reactive-power handling;
- Max / Min / Average calculations;
- normal engineering-summary formatting;
- standard chart generation;
- current harmonic distortion below the detailed-harmonic-analysis threshold.

The synthetic average current THD is approximately:

```text
4.21%
```

Because average `A %THD RMS` is below 10%, the application follows the standard analysis path.

Original executable versus refactored implementation:

```text
PARITY CHECK: PASSED
worksheet: 185 rows x 96 columns
cell values: identical
charts: 7 with identical titles and anchors
```

The corresponding public screenshot demonstrates the standard case with the average current-THD result highlighted in green.

---

## Scenario 2 — high-THD case with automatic X2 multiplier

Input:

```text
examples/high_thd_measurement_X2.csv
```

Generated workbook:

```text
examples/high_thd_analysis_output.xlsx
```

This scenario deliberately exercises several additional processing branches:

- semicolon-delimited CSV ingestion;
- decimal-comma numeric parsing;
- automatic filename multiplier detection;
- `X2` measurement scaling;
- positive-power processing;
- current harmonic distortion above the detailed-analysis threshold;
- automatic generation of additional harmonic diagnostics.

The filename convention causes the application to detect:

```text
X2
```

and apply the corresponding multiplier to the intended electrical quantities.

The synthetic average current THD is approximately:

```text
14.54%
```

Because average `A %THD RMS` exceeds 10%, the application generates the normal chart set plus the detailed harmonic-analysis charts.

Original executable versus refactored implementation:

```text
PARITY CHECK: PASSED
worksheet: 185 rows x 93 columns
cell values: identical
charts: 23 with identical titles and anchors
```

The corresponding public screenshots demonstrate:

- the elevated THD result highlighted in red; and
- the additional harmonic plots generated by the high-THD branch.

---

## Final rebuilt-executable validation

After the public implementation and Windows packaging were finalized, the rebuilt `Analyzer.exe` was run against both public synthetic scenarios.

The workbooks produced by the final standalone executable were compared with the validated public reference workbooks using the same parity utility.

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

These checks provide release-level evidence that the rebuilt standalone Windows application preserves the validated public behavior for both demonstration paths.

---

## Validation summary

| Evidence | Result |
|---|---|
| Automated Python tests | 32 passed |
| Historical real-reference parity | Passed |
| Standard synthetic scenario parity | Passed |
| High-THD + X2 scenario parity | Passed |
| Final rebuilt EXE — standard scenario | Passed |
| Final rebuilt EXE — high-THD + X2 scenario | Passed |
| Historical reference workbook values | Identical |
| Standard scenario workbook values | Identical |
| High-THD scenario workbook values | Identical |
| Standard scenario charts | 7 identical |
| High-THD scenario charts | 23 identical |

---

## Evidence boundary

The validation demonstrates behavioral parity for the explicitly tested workflows and scenarios.

It does not claim formal equivalence for every theoretically possible CSV input.

Instead, the evidence combines:

- automated coverage of the defined processing rules;
- direct comparison against the original professional executable;
- a large historical reference case;
- a normal synthetic public case;
- an intentionally high-THD case;
- automatic multiplier processing;
- alternate delimiter and decimal conventions;
- workbook-value comparison;
- chart-generation comparison;
- final rebuilt-executable checks on both public scenarios.

Within those tested boundaries, the portfolio refactor and final standalone Windows build reproduce the validated observable behavior of the application.
