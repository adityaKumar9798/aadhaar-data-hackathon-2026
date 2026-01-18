# Aadhaar Enrolment, Demographic and Biometric Trends Analysis

## Project Overview
This project analyzes Aadhaar enrolment, demographic, and biometric data from UIDAI to provide administrative decision support through comprehensive data analysis and interactive dashboards.

## Dataset Information
- **Aadhaar Enrolment Dataset**: Contains enrolment statistics by age groups, location, and date
- **Aadhaar Demographic Dataset**: Contains demographic update statistics by age groups and location  
- **Aadhaar Biometric Dataset**: Contains biometric update statistics by age groups and location

## Project Structure
```
├── requirements.txt                 # Python dependencies
├── README.md                       # Project documentation
├── aadhaar_analysis.ipynb          # Main analysis notebook
├── dashboard.py                    # Streamlit dashboard application
├── data/                           # Dataset files
│   ├── enrolment/                  # Enrolment data files
│   ├── demographic/                # Demographic data files
│   └── biometric/                  # Biometric data files
├── outputs/                        # Analysis outputs
│   ├── visualizations/             # Generated charts and graphs
│   └── reports/                    # Final reports
└── utils/                          # Utility functions
    └── data_processing.py          # Data processing functions
```

## Installation
```bash
pip install -r requirements.txt
```

## Running the Analysis
1. Open Jupyter Notebook:
```bash
jupyter lab aadhaar_analysis.ipynb
```

2. Run the Streamlit Dashboard:
```bash
streamlit run dashboard.py
```

## Key Features
- Comprehensive EDA with univariate, bivariate, and trivariate analysis
- Interactive dashboard with filters and real-time updates
- Professional visualizations using matplotlib, seaborn, and plotly
- KPI cards for key metrics
- State-wise and temporal analysis
- Gender and age-group distribution analysis

## Author
Data Analytics Project - MCA Final Submission
