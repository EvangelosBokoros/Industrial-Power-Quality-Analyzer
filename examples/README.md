# Public Analyzer Example Scenarios

These files are fully synthetic and contain no customer or factory measurements.

## `standard_measurement.csv`

Designed to demonstrate:

- comma-delimited CSV ingestion
- no filename multiplier
- negative mean `kW`, triggering the Analyzer's polarity-correction path
- `PF` / `DPF` absolute-value handling associated with negative mean `kW`
- absolute `kVAR` handling
- standard Max / Min / Avg statistics
- the 7 standard charts
- average `A %THD RMS` below 10%, so no detailed harmonic chart block is created

Synthetic average `A %THD RMS`: **4.215%**

Expected console message:

```text
ℹ️ No multiplier detected in file name. Proceeding without scaling.
```

## `high_thd_measurement_X2.csv`

Designed to demonstrate:

- semicolon-delimited CSV ingestion
- decimal-comma numeric parsing
- automatic trailing `X2` multiplier detection
- automatic scaling of the exact measurement columns supported by the application
- positive-power path (no polarity correction)
- average `A %THD RMS` above 10%
- the 7 standard charts **plus 16 detailed harmonic charts**

Synthetic average `A %THD RMS`: **14.545%**

Expected console message:

```text
🔢 Multiplier detected in file name: 2.0
```

## Generate the exact public example workbooks

Run the current Analyzer against each CSV and save the outputs as:

```text
standard_analysis_output.xlsx
high_thd_analysis_output.xlsx
```

Using the Analyzer itself is intentional: the committed example workbooks will then be direct artifacts of the exact application behavior demonstrated by the repository.
