import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')  # gets rid of annoying warnings

# tried different styles, this one looks decent
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# load the data
print("Loading data from assignment.xlsx...")
try:
    df = pd.read_excel('assignment.xlsx')
    print(f"Loaded {len(df)} rows")
    print()
except FileNotFoundError:
    print("Can't find assignment.xlsx - make sure it's in the same folder!")
    exit(1)
except Exception as e:
    print(f"Something went wrong: {e}")
    exit(1)

print("="*80)
print("CAMPAIGN ANALYSIS REPORT")
print("="*80)
print()

# check what columns we have
print("Columns in the file:")
print(df.columns.tolist())
print()

# need to keep track of text columns so we don't mess them up
text_columns = []
for col in df.columns:
    if df[col].dtype == 'object':
        text_columns.append(col)

# ============================================================================
# TASK 1: DATA CLEANING
# ============================================================================
print("TASK 1: DATA CLEANING")
print("-"*80)

# Check for missing values
print("\n1. Missing Values:")
print(df.isnull().sum())

# figure out which columns are numbers
numeric_cols = []
for col in df.columns:
    if col in text_columns:
        continue  # skip text ones
    if df[col].dtype in ['int64', 'float64']:
        numeric_cols.append(col)
    else:
        # try converting to number
        try:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            if df[col].notna().any():
                numeric_cols.append(col)
        except:
            pass

# fill missing with 0
for col in numeric_cols:
    df[col].fillna(0, inplace=True)

print("\n2. Data Types:")
print(df.dtypes)

print("\n3. Stats:")
print(df[numeric_cols].describe())

# check for duplicates
rows_before = len(df)
df = df.drop_duplicates()
dupes = rows_before - len(df)
print(f"\n4. Removed {dupes} duplicate rows")
print(f"   Rows now: {len(df)}")

# helper function to find columns
def find_column(df, patterns):
    for col in df.columns:
        col_lower = str(col).lower()
        for pattern in patterns:
            if pattern.lower() in col_lower:
                return col
    return None

# map the column names to what we need
col_map = {
    'ad_set': find_column(df, ['ad set name', 'campaign name', 'ad name']),
    'objective': find_column(df, ['objective']),
    'budget_type': find_column(df, ['budget type', 'budget']),
    'amount_spent': find_column(df, ['amount spent', 'spend', 'cost']),
    'result_type': find_column(df, ['result type']),
    'results': find_column(df, ['results', 'conversions', 'purchases']),
    'cost_per_result': find_column(df, ['cost per result', 'cpa', 'cost per']),
    'reach': find_column(df, ['reach']),
    'impressions': find_column(df, ['impressions']),
    'frequency': find_column(df, ['frequency']),
    'messaging': find_column(df, ['messaging', 'conversations']),
    'adds_to_cart': find_column(df, ['adds to cart', 'add to cart', 'atc']),
    'checkouts': find_column(df, ['checkout', 'initiated'])
}

print("\n5. Column Mapping:")
for key, val in col_map.items():
    print(f"   {key}: {val}")


# ============================================================================
# TASK 2: PERFORMANCE ANALYSIS
# ============================================================================
print("\n\n" + "="*80)
print("TASK 2: PERFORMANCE ANALYSIS")
print("-"*80)

# get the actual column names from our mapping
ad_col = col_map['ad_set'] or df.columns[0]
spend_col = col_map['amount_spent']
results_col = col_map['results']
cpr_col = col_map['cost_per_result']
reach_col = col_map['reach']
impressions_col = col_map['impressions']
freq_col = col_map['frequency']
msg_col = col_map['messaging']
cart_col = col_map['adds_to_cart']
checkout_col = col_map['checkouts']

# group by campaign name to get summary
agg_dict = {}
if spend_col: agg_dict[spend_col] = 'first'
if results_col: agg_dict[results_col] = 'first'
if cpr_col: agg_dict[cpr_col] = 'first'
if reach_col: agg_dict[reach_col] = 'first'
if impressions_col: agg_dict[impressions_col] = 'first'
if freq_col: agg_dict[freq_col] = 'first'
if msg_col: agg_dict[msg_col] = 'first'
if cart_col: agg_dict[cart_col] = 'first'
if checkout_col: agg_dict[checkout_col] = 'first'

summary = df.groupby(ad_col).agg(agg_dict).reset_index()

print("\n1. Campaign Summary:")
print(summary.to_string())

if results_col and spend_col and cpr_col:
    print("\n2. Best Performers:")
    print("\n   a) By Results (Highest):")
    best = summary.nlargest(3, results_col)
    print(best[[ad_col, results_col, spend_col, cpr_col]])

if reach_col and impressions_col:
    print("\n   b) By Reach:")
    best = summary.nlargest(3, reach_col)
    print(best[[ad_col, reach_col, impressions_col]])

if cpr_col and results_col and spend_col:
    print("\n   c) Best Cost Efficiency:")
    best = summary.nsmallest(3, cpr_col)
    print(best[[ad_col, cpr_col, results_col, spend_col]])

    print("\n3. Worst Performers:")
    print("\n   a) Highest Cost per Result:")
    worst = summary.nlargest(3, cpr_col)
    print(worst[[ad_col, cpr_col, results_col, spend_col]])

if reach_col and impressions_col:
    print("\n   b) Lowest Reach:")
    worst = summary.nsmallest(3, reach_col)
    print(worst[[ad_col, reach_col, impressions_col]])

# ============================================================================
# TASK 3: ROI CALCULATION
# ============================================================================
print("\n\n" + "="*80)
print("TASK 3: ROI ANALYSIS")
print("-"*80)

# assuming $100 per purchase - can change this if needed
AVG_REVENUE = 100

if results_col and spend_col:
    summary['Total Revenue'] = summary[results_col] * AVG_REVENUE
    summary['Profit'] = summary['Total Revenue'] - summary[spend_col]
    summary['ROI (%)'] = ((summary['Profit'] / summary[spend_col]) * 100).round(2)

    print(f"\nAssuming ${AVG_REVENUE} revenue per purchase")
    print("\nROI Analysis:")
    print(summary[[ad_col, spend_col, 'Total Revenue', 'Profit', 'ROI (%)']].to_string())

    print("\n1. Best ROI:")
    best = summary.nlargest(3, 'ROI (%)')
    print(best[[ad_col, 'ROI (%)', 'Profit', spend_col]])

    print("\n2. Worst ROI:")
    worst = summary.nsmallest(3, 'ROI (%)')
    print(worst[[ad_col, 'ROI (%)', 'Profit', spend_col]])

# ============================================================================
# TASK 4: RECOMMENDATIONS
# ============================================================================
print("\n\n" + "="*80)
print("TASK 4: RECOMMENDATIONS")
print("-"*80)

if 'ROI (%)' in summary.columns:
    print("\n1. Campaigns to Keep (Profitable):")
    keep = summary[summary['ROI (%)'] > 0]
    print(f"   {len(keep)} campaigns are making money")
    for idx, row in keep.iterrows():
        print(f"   - {str(row[ad_col])[:50]}... | ROI: {row['ROI (%)']}% | Cost/Result: ${row[cpr_col]:.2f}")

    print("\n2. Campaigns to Optimize (Could be better):")
    optimize = summary[
        (summary[cpr_col] > summary[cpr_col].median()) &
        (summary['ROI (%)'] > -50)
    ]
    print(f"   {len(optimize)} campaigns need work")
    for idx, row in optimize.iterrows():
        print(f"   - {str(row[ad_col])[:50]}... | Cost/Result: ${row[cpr_col]:.2f}")

    print("\n3. Campaigns to Stop (Not working):")
    stop = summary[summary['ROI (%)'] < -50]
    if len(stop) > 0:
        print(f"   {len(stop)} campaigns should be stopped")
        for idx, row in stop.iterrows():
            print(f"   - {str(row[ad_col])[:50]}... | ROI: {row['ROI (%)']}%")
    else:
        print("   None - all campaigns are ok")

    print("\n4. Key Insights:")
    avg_cpr = summary[cpr_col].mean()
    avg_roi = summary['ROI (%)'].mean()
    print(f"   - Avg Cost per Result: ${avg_cpr:.2f}")
    print(f"   - Avg ROI: {avg_roi:.2f}%")
    print(f"   - Total Spent: ${summary[spend_col].sum():.2f}")
    print(f"   - Total Results: {summary[results_col].sum()}")

    print("\n5. Tips for Future:")
    print("   - Try to keep cost per result under $20")
    print("   - Scale up campaigns with ROI over 100%")
    print("   - Test different audiences for underperforming ones")
    print("   - Update ad creative regularly")
    print("   - Watch frequency - over 3 usually means ad fatigue")

# ============================================================================
# TASK 5: VISUALIZATIONS
# ============================================================================
print("\n\n" + "="*80)
print("TASK 5: CREATING CHARTS")
print("-"*80)

# make output folder
import os
out_dir = "campaign_reports"
if not os.path.exists(out_dir):
    os.makedirs(out_dir)
    print(f"\nCreated folder: {out_dir}")

# Chart 1 - comparing spend vs revenue
if spend_col and 'Total Revenue' in summary.columns:
    plt.figure(figsize=(14, 8))
    x = np.arange(len(summary))
    plt.bar(x, summary[spend_col], alpha=0.7, label='Spent', color='#FF6B6B')
    plt.bar(x, summary['Total Revenue'], alpha=0.7, label='Revenue', color='#4ECDC4')
    plt.xlabel('Campaign', fontsize=12, fontweight='bold')
    plt.ylabel('Amount (USD)', fontsize=12, fontweight='bold')
    plt.title('Spend vs Revenue by Campaign', fontsize=16, fontweight='bold')
    plt.xticks(x, range(1, len(summary)+1), rotation=0)
    plt.legend(fontsize=10)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(f'{out_dir}/1_campaign_comparison.png', dpi=300, bbox_inches='tight')
    print("Saved: 1_campaign_comparison.png")
    plt.close()

# Chart 2 - scatter plot
if spend_col and results_col and reach_col and 'ROI (%)' in summary.columns:
    plt.figure(figsize=(12, 8))
    plt.scatter(summary[spend_col], summary[results_col], 
                s=summary[reach_col]/500, alpha=0.6, c=summary['ROI (%)'],
                cmap='RdYlGn', edgecolors='black', linewidth=1)
    plt.xlabel('Spend (USD)', fontsize=12, fontweight='bold')
    plt.ylabel('Results', fontsize=12, fontweight='bold')
    plt.title('Spend vs Results (size=reach, color=ROI)', fontsize=16, fontweight='bold')
    plt.colorbar(label='ROI (%)')
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(f'{out_dir}/2_spend_vs_results.png', dpi=300, bbox_inches='tight')
    print("Saved: 2_spend_vs_results.png")
    plt.close()

# Chart 3 - ROI bar chart
if 'ROI (%)' in summary.columns:
    plt.figure(figsize=(14, 8))
    colors = ['#2ECC71' if x > 0 else '#E74C3C' for x in summary['ROI (%)']]
    plt.bar(range(len(summary)), summary['ROI (%)'], color=colors, alpha=0.7, edgecolor='black')
    plt.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
    plt.xlabel('Campaign #', fontsize=12, fontweight='bold')
    plt.ylabel('ROI (%)', fontsize=12, fontweight='bold')
    plt.title('ROI by Campaign (green=profitable, red=loss)', fontsize=16, fontweight='bold')
    plt.xticks(range(len(summary)), range(1, len(summary)+1))
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(f'{out_dir}/3_roi_trends.png', dpi=300, bbox_inches='tight')
    print("Saved: 3_roi_trends.png")
    plt.close()

# Chart 4 - cost per result
if cpr_col:
    plt.figure(figsize=(14, 8))
    sorted_data = summary.sort_values(cpr_col)
    avg = summary[cpr_col].mean()
    colors = ['#2ECC71' if x < avg else '#E74C3C' for x in sorted_data[cpr_col]]
    plt.barh(range(len(sorted_data)), sorted_data[cpr_col], color=colors, alpha=0.7, edgecolor='black')
    plt.axvline(x=avg, color='blue', linestyle='--', linewidth=2, label=f'Avg: ${avg:.2f}')
    plt.ylabel('Campaign #', fontsize=12, fontweight='bold')
    plt.xlabel('Cost per Result (USD)', fontsize=12, fontweight='bold')
    plt.title('Cost Efficiency (green=good, red=expensive)', fontsize=16, fontweight='bold')
    plt.yticks(range(len(sorted_data)), range(1, len(sorted_data)+1))
    plt.legend()
    plt.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    plt.savefig(f'{out_dir}/4_cost_per_result.png', dpi=300, bbox_inches='tight')
    print("Saved: 4_cost_per_result.png")
    plt.close()

# Chart 5 - reach and frequency
if reach_col and freq_col:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

    # reach
    ax1.bar(range(len(summary)), summary[reach_col], color='#3498DB', alpha=0.7, edgecolor='black')
    ax1.set_xlabel('Campaign #', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Reach', fontsize=12, fontweight='bold')
    ax1.set_title('Reach by Campaign', fontsize=14, fontweight='bold')
    ax1.set_xticks(range(len(summary)))
    ax1.set_xticklabels(range(1, len(summary)+1))
    ax1.grid(axis='y', alpha=0.3)

    # frequency
    ax2.bar(range(len(summary)), summary[freq_col], color='#9B59B6', alpha=0.7, edgecolor='black')
    ax2.axhline(y=3, color='red', linestyle='--', linewidth=2, label='Fatigue Threshold')
    ax2.set_xlabel('Campaign #', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Frequency', fontsize=12, fontweight='bold')
    ax2.set_title('Frequency by Campaign', fontsize=14, fontweight='bold')
    ax2.set_xticks(range(len(summary)))
    ax2.set_xticklabels(range(1, len(summary)+1))
    ax2.legend()
    ax2.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    plt.savefig(f'{out_dir}/5_reach_frequency.png', dpi=300, bbox_inches='tight')
    print("Saved: 5_reach_frequency.png")
    plt.close()

# Chart 6 - conversion funnel
if reach_col and msg_col and results_col:
    fig, ax = plt.subplots(figsize=(12, 8))
    stages = ['Reach']
    vals = [summary[reach_col].sum()]
    
    if msg_col:
        stages.append('Conversations')
        vals.append(summary[msg_col].sum())
    if cart_col:
        stages.append('Cart')
        vals.append(summary[cart_col].sum())
    if checkout_col:
        stages.append('Checkout')
        vals.append(summary[checkout_col].sum())
    if results_col:
        stages.append('Purchases')
        vals.append(summary[results_col].sum())

    colors_list = ['#3498DB', '#2ECC71', '#F39C12', '#E67E22', '#E74C3C'][:len(stages)]
    bars = ax.barh(stages, vals, color=colors_list, alpha=0.8, edgecolor='black', linewidth=1.5)

    # add labels
    for bar, val in zip(bars, vals):
        width = bar.get_width()
        ax.text(width + max(vals)*0.01, bar.get_y() + bar.get_height()/2, 
                f'{int(val):,}', ha='left', va='center', fontweight='bold', fontsize=11)

    ax.set_xlabel('Count', fontsize=12, fontweight='bold')
    ax.set_title('Conversion Funnel', fontsize=16, fontweight='bold')
    ax.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    plt.savefig(f'{out_dir}/6_conversion_funnel.png', dpi=300, bbox_inches='tight')
    print("Saved: 6_conversion_funnel.png")
    plt.close()

# save cleaned data
summary.to_excel(f'{out_dir}/cleaned_campaign_data.xlsx', index=False)
print("Saved: cleaned_campaign_data.xlsx")

print("\n" + "="*80)
print("DONE!")
print("="*80)
print(f"\nAll files saved in '{out_dir}' folder:")
print("  - 6 charts (PNG)")
print("  - 1 cleaned dataset (Excel)")
print("\nRun generate_report.py to create the PDF report")
print("="*80)
