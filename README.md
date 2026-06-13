# Data Visualization — Week 9 Visual Analytics Lab

**Author:** Shruti Malik  
**Course:** Visual Analytics Lab — Week 9  
**Instructor:** Dr. C  
**Date:** June 2026

---

## Overview

This repository contains the complete deliverables for the **Week 9 Visual Analytics Lab** assignment. The project demonstrates end-to-end data visualization using Python's open-source data science ecosystem — **Pandas**, **Matplotlib**, and **Seaborn** — applied to the EPA 2012 Fuel Economy Dataset.

The analysis explores the relationship between fuel type, vehicle class, drive configuration, and fuel efficiency (City MPG and Highway MPG) across 419 passenger vehicles tested by the U.S. Environmental Protection Agency in 2012.

---

## Dataset

**File:** `FuelDataEPA2012.xlsx`  
**Source:** U.S. Environmental Protection Agency — [Fuel Economy Data](https://www.fueleconomy.gov/feg/download.shtml)  
**Records:** 419 vehicles  
**Fields:**

| Field | Type | Description |
|---|---|---|
| Car | int64 | Vehicle identifier |
| Displ | float64 | Engine displacement (liters) |
| Cyl | int64 | Number of cylinders |
| Drive | object | Drive configuration (2WD / 4WD) |
| Fuel | object | Fuel type (Gasoline / Diesel / CNG) |
| Veh Class | object | Vehicle class (small car, midsize car, SUV, large car, station wagon) |
| City MPG | int64 | City fuel efficiency (miles per gallon) |
| Hwy MPG | int64 | Highway fuel efficiency (miles per gallon) |

---

## Visualizations

Five academic-grade charts were generated using `generate_charts.py`:

| File | Chart Type | Description |
|---|---|---|
| `chart1_bar.png` | Grouped Bar Chart | Average City vs Highway MPG by Fuel Type |
| `chart2_scatter.png` | Scatter Plot | City vs Highway MPG correlation (r = 0.72), colored by Fuel, shaped by Drive |
| `chart3_bubble.png` | Bubble Scatter Plot | Fuel Efficiency by Vehicle Class and Fuel Type |
| `chart4_hist_city.png` | Histogram | Distribution of City MPG (peak: 24–28 MPG) |
| `chart5_hist_hwy.png` | Histogram | Distribution of Highway MPG (peak: 32–34 MPG) |

### Key Findings
- **Diesel** vehicles have the highest average fuel efficiency (City: 29.1 MPG / Hwy: 38.1 MPG)
- **CNG** vehicles average 27.0 / 38.0 MPG
- **Gasoline** vehicles average 26.9 / 34.5 MPG
- City and Highway MPG have a **moderate-to-strong positive correlation (r = 0.72)**
- City MPG is **right-skewed**, concentrated in the 24–28 MPG range
- Highway MPG follows a **near-normal distribution**, peaking at 32–34 MPG

---

## How to Run

### Requirements
```bash
pip install pandas matplotlib seaborn openpyxl
```

### Generate Charts
```bash
python generate_charts.py
```

This will produce all 5 chart PNG files in the same directory.

---

## Repository Contents

```
Data-Visualization/
├── FuelDataEPA2012.xlsx          # Source dataset (EPA 2012)
├── generate_charts.py            # Python script to generate all 5 visualizations
├── chart1_bar.png                # Figure 1: Grouped Bar Chart
├── chart2_scatter.png            # Figure 2: Scatter Plot
├── chart3_bubble.png             # Figure 3: Bubble Scatter Plot
├── chart4_hist_city.png          # Figure 4: City MPG Histogram
├── chart5_hist_hwy.png           # Figure 5: Highway MPG Histogram
├── Week9_VisualAnalyticsLab_ShrutiMalik.pdf   # Final submitted paper
└── README.md                     # This file
```

---

## AI Tool Disclosure

This project was completed with the assistance of the following generative AI tools, cited per APA (September 2025) guidelines:

- **Google Gemini (Gemini 3.1 Pro)** — Used for code generation, Python visualization scripting, and paper drafting support.
- **Anthropic Claude (Claude Sonnet 4.6)** — Used for paper drafting, editing, accuracy review, and rubric alignment.

All analytical claims were independently verified against the actual dataset.

---

## References

- Anthropic. (2026, June 11–13). *Week 9 Visual Analytics Lab — paper drafting, editing, and accuracy review* [Generative AI chat]. Claude (Claude Sonnet 4.6). https://www.anthropic.com
- Cairo, A. (2016). *The truthful art: Data, charts, and maps for communication.* New Riders.
- Environmental Protection Agency. (2012). *EPA fuel economy data 2012* [Dataset]. https://www.fueleconomy.gov/feg/download.shtml
- Few, S. (2009). *Now you see it: Simple visualization techniques for quantitative analysis.* Analytics Press.
- Google. (2026, June 11–13). *Week 9 Visual Analytics Lab — code generation and Python visualization support* [Generative AI chat]. Gemini (Gemini 3.1 Pro). https://gemini.google.com
- Shneiderman, B. (1996). The eyes have it. *Proceedings of the IEEE Symposium on Visual Languages*, 336–343.
- Tufte, E. R. (2001). *The visual display of quantitative information* (2nd ed.). Graphics Press.
- Ware, C. (2012). *Information visualization: Perception for design* (3rd ed.). Morgan Kaufmann.
- Waskom, M. (2021). Seaborn: Statistical data visualization. *Journal of Open Source Software*, 6(60), 3021.
- Yau, N. (2011). *Visualize this.* Wiley.
