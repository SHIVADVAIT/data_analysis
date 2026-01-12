# 📊 Campaign Performance Analysis Project

## Overview
This project provides a comprehensive analysis of marketing campaign data from `assignment.xlsx`. It automatically cleans data, analyzes performance metrics, calculates ROI, generates professional charts, and creates a detailed PDF report with strategic recommendations.

## Files Included
- `campaign_analysis.py` - Main analysis script that processes data and creates charts
- `generate_report.py` - PDF report generator with detailed insights
- `README.md` - This file

## How to Run

### Step 1: Install Required Packages
```powershell
pip install pandas numpy matplotlib seaborn openpyxl reportlab
```

### Step 2: Run the Analysis
```powershell
python campaign_analysis.py
```

This will:
- Clean and analyze the campaign data
- Generate 6 professional charts (PNG files)
- Create a cleaned Excel dataset
- Display analysis results in the terminal
- Save all outputs in `campaign_reports` folder

### Step 3: Generate the PDF Report
```powershell
python generate_report.py
```

This will:
- Create a comprehensive PDF report
- Include all visualizations and insights
- Save as `campaign_reports/Campaign_Analysis_Report.pdf`

### Step 4: Run Both Scripts at Once (Optional)
```powershell
python campaign_analysis.py; python generate_report.py
```

## Output Files

After running, you'll find in the `campaign_reports` folder:

### Visualizations (PNG)
1. `1_campaign_comparison.png` - Spend vs Revenue comparison
2. `2_spend_vs_results.png` - Scatter plot of spending efficiency
3. `3_roi_trends.png` - ROI distribution by campaign
4. `4_cost_per_result.png` - Cost efficiency comparison
5. `5_reach_frequency.png` - Reach and frequency analysis
6. `6_conversion_funnel.png` - Overall conversion funnel

### Data
- `cleaned_campaign_data.xlsx` - Cleaned dataset with all metrics

### Report
- `Campaign_Analysis_Report.pdf` - Complete analysis report (8 pages)

## What the Analysis Covers

1. **Data Cleaning** - Handles missing values, validates formats
2. **Performance Analysis** - Identifies best/worst campaigns
3. **ROI Calculation** - Calculates profitability metrics
4. **Recommendations** - Strategic insights for improvement
5. **Visualizations** - Professional charts and graphs
6. **Comprehensive Report** - PDF with all findings

## Quick Start (All-in-One)

Just run these commands in PowerShell:

```powershell
cd "C:\Users\Shivansh sharma\Downloads\assigntwo"
python campaign_analysis.py
python generate_report.py
```

Then check the `campaign_reports` folder for all results!

## Troubleshooting

**If you get import errors:**
```powershell
pip install --upgrade pandas numpy matplotlib seaborn openpyxl reportlab
```

**If charts don't display:**
- They are automatically saved as PNG files in `campaign_reports` folder
- No need to display them on screen

**If PDF generation fails:**
- Make sure reportlab is installed: `pip install reportlab`
- Check that all PNG files were created first

## Need Help?

The analysis script outputs detailed information to the console. Read the terminal output to see:
- Data cleaning summary
- Performance metrics
- ROI calculations
- Key recommendations
