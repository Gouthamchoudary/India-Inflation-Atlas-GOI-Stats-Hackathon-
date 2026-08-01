# India-Inflation-Atlas-GOI-Stats-Hackathon-
Analysed Consumer Price Index (CPI) data and built a linear regression model for inflation forecasting from the cpi dataset 2012-2025 Jan. • Developed several graphs and a choropleth map for visualizing inflation trends across India and trends
## DataSets
<img width="669" height="243" alt="image" src="https://github.com/user-attachments/assets/b0221766-f316-435f-bfac-a6473e794ae9" />

<img width="860" height="456" alt="image" src="https://github.com/user-attachments/assets/e86b0045-dc73-42ac-8793-531b81eddac1" />

## Data Visualisation
![image](https://github.com/user-attachments/assets/775c12a7-1249-47c4-991d-aa63bf2f715e)

## System Architecture

```
                                 ┌─────────────────────────────────┐
                                 │   Raw MoSPI Datasets (CSV)      │
                                 │   • itemIndex.csv               │
                                 │   • stateIndex.csv              │
                                 │   • theGeneralIndex.csv         │
                                 └────────────────┬────────────────┘
                                                  │
                                                  ▼
 ┌──────────────────────────────────────────────────────────────────────────────────┐
 │                            Data Preprocessing Layer                              │
 │  • Date synthesis: (Year, Month) -> pd.Timestamp                                 │
 │  • Vectorized filtering & group aggregations                                      │
 └────────────────────────────────────────┬─────────────────────────────────────────┘
                                          │
                                          ▼
 ┌──────────────────────────────────────────────────────────────────────────────────┐
 │                        Dash Core & UI Layout Component                           │
 │  • Responsive Header Navbar & Theme Switcher Store                               │
 │  • Offcanvas Information Drawers & KPI Cards                                     │
 │  • Dynamic View Selector Tabs (Item / State / Compare / Forecast)                 │
 └────────────────────────────────────────┬─────────────────────────────────────────┘
                                          │
                                          ▼
 ┌──────────────────────────────────────────────────────────────────────────────────┐
 │                         Reactive Callbacks System                                │
 │  ┌────────────────────────┬─────────────────────────┬─────────────────────────┐  │
 │  │   Item Analytics       │   Geospatial & State    │   ML Forecast Engine    │  │
 │  │   (Line/Heatmap/Season)│   (Choropleth/Radar)    │   (LinReg & 95% CI)     │  │
 │  └────────────────────────┴─────────────────────────┴─────────────────────────┘  │
 └────────────────────────────────────────┬─────────────────────────────────────────┘
                                          │
                                          ▼
                                 ┌─────────────────────────────────┐
                                 │ Interactive Plotly Dashboard &  │
                                 │ Automated Analytics Insights    │
                                 └─────────────────────────────────┘
```

---

## Comparision between Items
example:
![image](https://github.com/user-attachments/assets/8028c766-9a29-4c3c-ab9a-754852776e18)
![image](https://github.com/user-attachments/assets/fc533154-902b-4972-ba05-0bb4c223666a)

## seasonal Decomposition
Mango vs Tomato vs Onion
![image](https://github.com/user-attachments/assets/cb4e078d-491b-4f2e-9095-2bb2a5dc709b)
![image](https://github.com/user-attachments/assets/5e167cf0-7a37-41b4-b551-92d60327479e)
![image](https://github.com/user-attachments/assets/d4d32b42-437d-45d9-a82a-4302f9e29e23)



## Project Directory Structure

```
India-Inflation-Atlas/
├── app.py                     # Main Plotly Dash application & callbacks
├── requirements.txt           # Required Python packages
├── Procfile                   # Web server deployment config (Heroku/Render)
├── README.md                  # Detailed documentation
├── itemIndex.csv              # Item-wise commodity price index dataset
├── stateIndex.csv             # State-wise CPI aggregated dataset
├── theGeneralIndex.csv        # General macro CPI index dataset
├── graph_viz.cpp              # C++ algorithm visualizer tool
├── datacleaning/              # Data wrangling & cleaning scripts
│   ├── check.py
│   ├── cleanup.py
│   ├── cleanup2.py
│   ├── errorAnalysis.py
│   └── replaceP.py
├── Data/                      # Supplemental HTML & config templates
└── Files and report/          # Hackathon documentation, slide deck & PDF reports
```

---
