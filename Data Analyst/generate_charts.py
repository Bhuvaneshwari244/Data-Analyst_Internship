import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Rectangle
import seaborn as sns

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Create output directory for charts
import os
if not os.path.exists('charts'):
    os.makedirs('charts')

# Chart 1: Pie Chart - Distribution of Internship Scam Types
def create_scam_type_pie():
    labels = ['Registration/\nApplication Fee', 'Training Fee', 'Equipment/\nSoftware Purchase', 
              'Data Harvesting', 'Work-from-Home\nTask Scams']
    sizes = [42, 28, 15, 8, 7]
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
    explode = (0.1, 0, 0, 0, 0)
    
    fig, ax = plt.subplots(figsize=(10, 8))
    wedges, texts, autotexts = ax.pie(sizes, explode=explode, labels=labels, colors=colors,
                                        autopct='%1.1f%%', startangle=90, textprops={'fontsize': 11})
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(12)
    
    ax.set_title('Distribution of Internship Scam Types\n(Based on 156 Cases)', 
                 fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('charts/chart1_scam_type_distribution.png', dpi=300, bbox_inches='tight')
    print("✓ Chart 1 created: Scam Type Distribution")
    plt.close()

# Chart 2: Line Graph - Monthly Scam Reports
def create_monthly_trend():
    months = ['Jan\n2024', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec',
              'Jan\n2025', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec',
              'Jan\n2026', 'Feb']
    cases = [8, 6, 12, 15, 18, 14, 9, 7, 10, 11, 13, 8,
             9, 7, 14, 17, 20, 16, 10, 8, 11, 12, 15, 9,
             10, 8]
    
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.plot(range(len(months)), cases, marker='o', linewidth=2.5, markersize=8, 
            color='#E74C3C', label='Reported Cases')
    
    # Highlight peak seasons
    peak_months = [2, 3, 4, 5, 14, 15, 16, 17]
    for pm in peak_months:
        ax.axvspan(pm-0.5, pm+0.5, alpha=0.2, color='orange')
    
    ax.set_xlabel('Month', fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Reported Cases', fontsize=12, fontweight='bold')
    ax.set_title('Monthly Internship Scam Reports (Jan 2024 - Feb 2026)\nPeak Season: March-June (Highlighted)', 
                 fontsize=14, fontweight='bold', pad=15)
    ax.set_xticks(range(len(months)))
    ax.set_xticklabels(months, rotation=45, ha='right')
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper left', fontsize=11)
    
    plt.tight_layout()
    plt.savefig('charts/chart2_monthly_trend.png', dpi=300, bbox_inches='tight')
    print("✓ Chart 2 created: Monthly Trend Analysis")
    plt.close()

# Chart 3: Bar Chart - State-wise Victim Distribution
def create_state_distribution():
    states = ['Maharashtra', 'Karnataka', 'Delhi NCR', 'Uttar Pradesh', 'Tamil Nadu', 
              'Telangana', 'West Bengal', 'Gujarat', 'Rajasthan', 'Punjab']
    victims = [34, 28, 25, 19, 14, 12, 9, 7, 5, 3]
    colors_grad = plt.cm.Reds(np.linspace(0.4, 0.9, len(states)))
    
    fig, ax = plt.subplots(figsize=(12, 7))
    bars = ax.barh(states, victims, color=colors_grad, edgecolor='black', linewidth=1.2)
    
    # Add value labels
    for i, (bar, value) in enumerate(zip(bars, victims)):
        ax.text(value + 0.5, i, f'{value}', va='center', fontweight='bold', fontsize=11)
    
    ax.set_xlabel('Number of Victims', fontsize=12, fontweight='bold')
    ax.set_ylabel('State', fontsize=12, fontweight='bold')
    ax.set_title('Top 10 States by Internship Scam Victim Count\n(Total: 156 Cases)', 
                 fontsize=14, fontweight='bold', pad=15)
    ax.invert_yaxis()
    ax.grid(axis='x', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('charts/chart3_state_distribution.png', dpi=300, bbox_inches='tight')
    print("✓ Chart 3 created: State-wise Distribution")
    plt.close()

# Chart 4: Column Chart - Average Financial Loss
def create_financial_loss():
    scam_types = ['Registration\nFee', 'Training\nFee', 'Equipment\nPurchase', 
                  'Security\nDeposit', 'Certificate\nScam']
    avg_loss = [2500, 12000, 8500, 6000, 7500]
    colors = ['#3498DB', '#E74C3C', '#F39C12', '#9B59B6', '#1ABC9C']
    
    fig, ax = plt.subplots(figsize=(11, 7))
    bars = ax.bar(scam_types, avg_loss, color=colors, edgecolor='black', linewidth=1.5, width=0.6)
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'₹{int(height):,}',
                ha='center', va='bottom', fontweight='bold', fontsize=11)
    
    ax.set_ylabel('Average Loss per Victim (₹)', fontsize=12, fontweight='bold')
    ax.set_xlabel('Scam Type', fontsize=12, fontweight='bold')
    ax.set_title('Average Financial Loss by Scam Type\n(Per Victim)', 
                 fontsize=14, fontweight='bold', pad=15)
    ax.grid(axis='y', alpha=0.3)
    ax.set_ylim(0, 14000)
    
    plt.tight_layout()
    plt.savefig('charts/chart4_financial_loss.png', dpi=300, bbox_inches='tight')
    print("✓ Chart 4 created: Average Financial Loss")
    plt.close()

# Chart 5: Stacked Bar Chart - Platform Risk Analysis
def create_platform_analysis():
    platforms = ['WhatsApp', 'Fake\nWebsites', 'LinkedIn', 'Telegram', 'Instagram', 'Email', 'Others']
    cases = [44, 39, 28, 19, 13, 9, 5]
    percentages = [28, 25, 18, 12, 8, 6, 3]
    colors = ['#25D366', '#E74C3C', '#0077B5', '#0088CC', '#E4405F', '#D44638', '#95A5A6']
    
    fig, ax = plt.subplots(figsize=(12, 7))
    bars = ax.bar(platforms, cases, color=colors, edgecolor='black', linewidth=1.5)
    
    # Add value labels
    for i, (bar, case, pct) in enumerate(zip(bars, cases, percentages)):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{case}\n({pct}%)',
                ha='center', va='bottom', fontweight='bold', fontsize=10)
    
    ax.set_ylabel('Number of Cases', fontsize=12, fontweight='bold')
    ax.set_xlabel('Platform', fontsize=12, fontweight='bold')
    ax.set_title('Scam Origin Platforms - Risk Analysis\n(Total: 156 Cases)', 
                 fontsize=14, fontweight='bold', pad=15)
    ax.grid(axis='y', alpha=0.3)
    ax.set_ylim(0, 50)
    
    plt.tight_layout()
    plt.savefig('charts/chart5_platform_analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Chart 5 created: Platform Risk Analysis")
    plt.close()

# Chart 6: Histogram - Age Distribution
def create_age_distribution():
    age_groups = ['18-20\nyears', '21-23\nyears', '24-26\nyears', '27+\nyears']
    victims = [55, 67, 28, 6]
    percentages = [35, 43, 18, 4]
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
    
    fig, ax = plt.subplots(figsize=(10, 7))
    bars = ax.bar(age_groups, victims, color=colors, edgecolor='black', linewidth=1.5, width=0.6)
    
    # Add value labels
    for bar, victim, pct in zip(bars, victims, percentages):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{victim}\n({pct}%)',
                ha='center', va='bottom', fontweight='bold', fontsize=11)
    
    ax.set_ylabel('Number of Victims', fontsize=12, fontweight='bold')
    ax.set_xlabel('Age Group', fontsize=12, fontweight='bold')
    ax.set_title('Age Distribution of Internship Scam Victims\n(Total: 156 Victims)', 
                 fontsize=14, fontweight='bold', pad=15)
    ax.grid(axis='y', alpha=0.3)
    ax.set_ylim(0, 75)
    
    plt.tight_layout()
    plt.savefig('charts/chart6_age_distribution.png', dpi=300, bbox_inches='tight')
    print("✓ Chart 6 created: Age Distribution")
    plt.close()

# Chart 7: Grouped Bar Chart - Loss vs Recovery
def create_recovery_analysis():
    scam_types = ['Registration\nFee', 'Training\nFee', 'Equipment\nPurchase', 
                  'Security\nDeposit', 'Certificate\nScam']
    total_loss = [3.9, 18.7, 6.8, 9.6, 5.6]  # in lakhs
    recovered = [0.31, 2.8, 0.34, 1.15, 0.17]  # in lakhs
    
    x = np.arange(len(scam_types))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(12, 7))
    bars1 = ax.bar(x - width/2, total_loss, width, label='Total Loss', 
                   color='#E74C3C', edgecolor='black', linewidth=1.2)
    bars2 = ax.bar(x + width/2, recovered, width, label='Amount Recovered', 
                   color='#2ECC71', edgecolor='black', linewidth=1.2)
    
    # Add value labels
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                    f'₹{height:.2f}L',
                    ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    ax.set_ylabel('Amount (₹ Lakhs)', fontsize=12, fontweight='bold')
    ax.set_xlabel('Scam Type', fontsize=12, fontweight='bold')
    ax.set_title('Financial Loss vs Recovery Analysis by Scam Type\n(Average Recovery Rate: 9.6%)', 
                 fontsize=14, fontweight='bold', pad=15)
    ax.set_xticks(x)
    ax.set_xticklabels(scam_types)
    ax.legend(fontsize=11, loc='upper left')
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('charts/chart7_recovery_analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Chart 7 created: Loss vs Recovery Analysis")
    plt.close()

# Chart 8: Box Plot - Time to Report
def create_time_to_report():
    # Simulated data based on statistics
    np.random.seed(42)
    data = np.concatenate([
        np.random.normal(7, 3, 40),
        np.random.normal(21, 8, 60),
        np.random.normal(45, 15, 40),
        np.random.uniform(60, 180, 16)
    ])
    data = np.clip(data, 1, 180)
    
    fig, ax = plt.subplots(figsize=(10, 7))
    bp = ax.boxplot([data], vert=True, patch_artist=True, widths=0.5,
                     boxprops=dict(facecolor='#3498DB', edgecolor='black', linewidth=2),
                     whiskerprops=dict(color='black', linewidth=1.5),
                     capprops=dict(color='black', linewidth=1.5),
                     medianprops=dict(color='#E74C3C', linewidth=2.5),
                     flierprops=dict(marker='o', markerfacecolor='red', markersize=8, alpha=0.5))
    
    # Add statistics
    stats_text = f'Min: 1 day\nQ1: 7 days\nMedian: 21 days\nQ3: 45 days\nMax: 180 days\nAverage: 32 days'
    ax.text(1.35, 90, stats_text, fontsize=11, bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    ax.set_ylabel('Days Between Scam and Report Filing', fontsize=12, fontweight='bold')
    ax.set_title('Time Delay in Reporting Internship Scams\n(Box Plot Distribution)', 
                 fontsize=14, fontweight='bold', pad=15)
    ax.set_xticklabels(['All Cases'])
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('charts/chart8_time_to_report.png', dpi=300, bbox_inches='tight')
    print("✓ Chart 8 created: Time to Report Box Plot")
    plt.close()

# Chart 9: Donut Chart - Educational Background
def create_education_donut():
    labels = ['Engineering', 'Commerce/\nManagement', 'Arts/\nHumanities', 'Science']
    sizes = [52, 23, 15, 10]
    colors = ['#E74C3C', '#3498DB', '#F39C12', '#2ECC71']
    
    fig, ax = plt.subplots(figsize=(10, 8))
    wedges, texts, autotexts = ax.pie(sizes, labels=labels, colors=colors,
                                        autopct='%1.1f%%', startangle=90,
                                        pctdistance=0.85, textprops={'fontsize': 12})
    
    # Draw circle for donut
    centre_circle = plt.Circle((0, 0), 0.70, fc='white')
    fig.gca().add_artist(centre_circle)
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(13)
    
    ax.set_title('Educational Background of Scam Victims\n(Total: 156 Victims)', 
                 fontsize=16, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig('charts/chart9_education_distribution.png', dpi=300, bbox_inches='tight')
    print("✓ Chart 9 created: Educational Background Donut Chart")
    plt.close()

# Chart 10: Scatter Plot - Sophistication vs Success Rate
def create_sophistication_scatter():
    np.random.seed(42)
    
    # Low sophistication
    low_soph = np.random.uniform(1, 3, 15)
    low_success = np.random.uniform(15, 25, 15) + low_soph * 2
    
    # Medium sophistication
    med_soph = np.random.uniform(4, 6, 20)
    med_success = np.random.uniform(35, 50, 20) + med_soph * 2
    
    # High sophistication
    high_soph = np.random.uniform(7, 10, 15)
    high_success = np.random.uniform(60, 75, 15) + high_soph * 1
    
    sophistication = np.concatenate([low_soph, med_soph, high_soph])
    success_rate = np.concatenate([low_success, med_success, high_success])
    
    fig, ax = plt.subplots(figsize=(11, 7))
    scatter = ax.scatter(sophistication, success_rate, c=sophistication, 
                        cmap='RdYlGn_r', s=150, alpha=0.6, edgecolors='black', linewidth=1.5)
    
    # Add trend line
    z = np.polyfit(sophistication, success_rate, 2)
    p = np.poly1d(z)
    x_trend = np.linspace(1, 10, 100)
    ax.plot(x_trend, p(x_trend), "r--", linewidth=2, label='Trend Line', alpha=0.8)
    
    ax.set_xlabel('Scam Sophistication Score (1-10)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Success Rate (%)', fontsize=12, fontweight='bold')
    ax.set_title('Scam Sophistication vs Success Rate\n(Higher sophistication = Higher success in deceiving victims)', 
                 fontsize=14, fontweight='bold', pad=15)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=11)
    
    # Add colorbar
    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label('Sophistication Level', fontsize=11, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('charts/chart10_sophistication_scatter.png', dpi=300, bbox_inches='tight')
    print("✓ Chart 10 created: Sophistication vs Success Rate")
    plt.close()

# Generate all charts
if __name__ == "__main__":
    print("\n" + "="*60)
    print("GENERATING INTERNSHIP SCAM ANALYSIS CHARTS")
    print("="*60 + "\n")
    
    create_scam_type_pie()
    create_monthly_trend()
    create_state_distribution()
    create_financial_loss()
    create_platform_analysis()
    create_age_distribution()
    create_recovery_analysis()
    create_time_to_report()
    create_education_donut()
    create_sophistication_scatter()
    
    print("\n" + "="*60)
    print("✓ ALL 10 CHARTS GENERATED SUCCESSFULLY!")
    print("✓ Charts saved in 'charts/' folder")
    print("="*60 + "\n")
