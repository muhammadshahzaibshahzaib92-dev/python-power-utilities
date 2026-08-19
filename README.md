# Python Power Utilities — ETAP Load Flow Data Visualization

A Python tool that reads ETAP-exported load flow results (CSV) and generates
visual charts using pandas and matplotlib — bridging ETAP simulation output
with Python-based reporting and analysis.

## What It Does

Reads a load flow results CSV (bus voltages and load values, as exported from
ETAP) and generates two charts side by side:

1. **Voltage % per Bus** — line chart showing voltage profile across all buses
2. **Load Distribution per Bus** — pie chart showing how load (MW) is distributed

## Sample Result

![Combined Chart](results/combined_chart.png)

The sample dataset shows 5 buses with voltages ranging from 96.8% to 100%,
and load distributed unevenly across buses (13.3% to 27.8% share) — useful
for quickly spotting undervoltage buses or load imbalance at a glance.

## Project Structure

```
python-power-utilities/
├── csv_to_chart.py              # Main script: reads CSV, generates charts
├── sample_loadflow_data.csv     # Sample ETAP-style load flow data
├── results/
│   └── combined_chart.png       # Generated output chart
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/python-power-utilities.git
   cd python-power-utilities
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the script:
   ```bash
   python csv_to_chart.py
   ```

   To use your own ETAP-exported data, replace `sample_loadflow_data.csv`
   with your file (keeping the same column names: `Bus_ID`, `Voltage_Mag_pct`,
   `Load_MW`), or edit the filename in `csv_to_chart.py`.

## Tools Used

- **Python 3**
- **pandas** — CSV reading and data handling
- **matplotlib** — chart generation

## Why This Project

Demonstrates the ability to bridge traditional power system tools (ETAP) with
Python-based data analysis and reporting — turning raw simulation exports into
clear, presentable visuals.

## Author

**Muhammad Shahzaib**
B.E. Electrical Engineering (Power), Air University, Islamabad
