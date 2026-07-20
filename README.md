# EDA Project — E-Commerce Shipment On-Time Delivery

Exploratory data analysis of an e-commerce shipping dataset, investigating factors
associated with whether an order reaches the customer on time.

## Dataset

`data/Train.csv` — 11,000 orders with the following columns:

| Column | Description |
|---|---|
| `ID` | Order identifier |
| `Warehouse_block` | Warehouse block (A–F) |
| `Mode_of_Shipment` | Shipment method (Ship, Flight, Road) |
| `Customer_care_calls` | Number of calls made for shipment inquiry |
| `Customer_rating` | Customer rating (1 = worst, 5 = best) |
| `Cost_of_the_Product` | Product cost |
| `Prior_purchases` | Number of prior purchases |
| `Product_importance` | Product importance category (low, medium, high) |
| `Gender` | Customer gender |
| `Discount_offered` | Discount offered on the order |
| `Weight_in_gms` | Product weight in grams |
| `Reached.on.Time_Y.N` | Target: 1 = not on time, 0 = on time |

## Project structure

```
eda_project/
├── data/
│   └── Train.csv              # Raw dataset
├── notebooks/
│   └── final_analysis.ipynb   # Interactive analysis notebook
├── outputs/
│   ├── figures/                # Generated plots (PNG)
│   └── reports/                # Generated reports
├── src/
│   ├── config.py               # Paths and constants
│   ├── data_loader.py           # CSV loading
│   ├── preprocessing.py         # Missing values, duplicates, column typing
│   ├── statistics.py            # Summary and descriptive statistics
│   ├── visualizations.py        # Plotting functions
│   └── utils.py                 # Output folder helpers
├── run_analysis.py             # Script entry point for the full pipeline
└── requirements.txt
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

Run the full analysis pipeline as a script:

```bash
python run_analysis.py
```

This prints dataset summary, missing-value counts, and descriptive statistics to
the console, and saves the following figures to `outputs/figures/`:

- `target_distribution.png` — class balance of the on-time delivery target
- `correlation_heatmap.png` — correlation matrix of numeric features
- `customer_rating.png` — distribution of customer ratings
- `discount_boxplot.png` — distribution of discounts offered
- `shipment_mode.png` — count of orders by shipment mode

Alternatively, open `notebooks/final_analysis.ipynb` for the interactive, narrative
version of the analysis.

## Requirements

- pandas
- numpy
- matplotlib
- seaborn
- scipy
- jupyter / ipykernel
