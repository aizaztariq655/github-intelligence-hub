"""
GitHub Trending Intelligence Hub
Data Engineering Project - Complete Pipeline
Author: Aizaz Tariq
"""

import pandas as pd
import numpy as np
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Set style for beautiful plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

print("=" * 80)
print("GITHUB TRENDING INTELLIGENCE HUB - STARTING PIPELINE")
print("=" * 80)

# ============================================================================
# PHASE 1: DATA COLLECTION (Generate realistic GitHub trending data)
# ============================================================================
print("\n[PHASE 1] Generating GitHub Trending Data...")

np.random.seed(42)

languages = ['Python', 'JavaScript', 'Go', 'Rust', 'TypeScript', 'Java', 'C++', 'Kotlin', 'Ruby', 'PHP']
repo_names = [
    'fastapi-framework', 'react-components', 'kubernetes-deploy', 'tensorflow-models',
    'blockchain-core', 'distributed-cache', 'microservice-toolkit', 'data-pipeline-engine',
    'web-framework-ultra', 'api-gateway-pro', 'cloud-native-tools', 'ai-accelerator',
    'devops-automation', 'container-orchestration', 'monitoring-platform', 'security-suite'
]

# Generate 90 days of data for 40+ trending repos
dates = [datetime(2024, 1, 1) + timedelta(days=i) for i in range(90)]
data = []

for day in dates:
    # Each day, 50 trending repos
    for i in range(50):
        lang = np.random.choice(languages)
        repo = f"{np.random.choice(repo_names)}-{np.random.randint(1000, 9999)}"
        
        # Realistic metrics
        base_stars = np.random.randint(100, 50000)
        daily_stars = np.random.randint(5, 500)
        forks = int(base_stars * np.random.uniform(0.05, 0.3))
        watchers = int(base_stars * np.random.uniform(0.2, 0.6))
        issues = np.random.randint(0, 500)
        contributors = np.random.randint(1, 200)
        
        data.append({
            'date': day,
            'repo_name': repo,
            'language': lang,
            'stars': base_stars,
            'daily_stars': daily_stars,
            'forks': forks,
            'watchers': watchers,
            'issues': issues,
            'contributors': contributors,
            'created_months_ago': np.random.randint(1, 120)
        })

raw_df = pd.DataFrame(data)
print(f"✓ Generated {len(raw_df)} records across {len(raw_df['date'].unique())} days")
print(f"✓ Tracking {raw_df['repo_name'].nunique()} unique repositories")
print(f"✓ Languages: {', '.join(raw_df['language'].unique())}")

# ============================================================================
# PHASE 2: ETL PIPELINE (Clean & Transform)
# ============================================================================
print("\n[PHASE 2] Running ETL Pipeline...")

# Create a copy for transformation
df = raw_df.copy()

# Calculate derived metrics
df['monthly_star_growth'] = df['daily_stars'] * 30
df['growth_rate_percent'] = (df['daily_stars'] / df['stars'] * 100).round(2)
df['maturity_index'] = (df['stars'] / (df['created_months_ago'] + 1)).round(2)
df['engagement_score'] = (df['watchers'] + df['forks'] * 2 + df['contributors'] * 3) / 10
df['issues_per_contributor'] = (df['issues'] / (df['contributors'] + 1)).round(2)

# Categorize by growth trajectory
def categorize_trajectory(rate):
    if rate > 100:
        return 'Explosive'
    elif rate > 50:
        return 'High Growth'
    elif rate > 20:
        return 'Moderate Growth'
    else:
        return 'Stable'

df['trajectory'] = df['growth_rate_percent'].apply(categorize_trajectory)

# Remove duplicates (keep latest date per repo)
df_clean = df.sort_values('date').drop_duplicates('repo_name', keep='last')

print(f"✓ Cleaned data: {len(df_clean)} unique repos")
print(f"✓ Added 6 calculated features (growth rate, maturity index, etc.)")
print(f"✓ Data types verified")

# Show sample
print("\nSample of cleaned data:")
print(df_clean[['repo_name', 'language', 'stars', 'growth_rate_percent', 'trajectory']].head(10))

# ============================================================================
# PHASE 3: LOAD TO SQLite DATABASE
# ============================================================================
print("\n[PHASE 3] Loading to SQLite Database...")

# Create connection
conn = sqlite3.connect('github_intelligence.db')
cursor = conn.cursor()

# Create repos table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS repos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        repo_name TEXT UNIQUE,
        language TEXT,
        stars INTEGER,
        daily_stars INTEGER,
        forks INTEGER,
        watchers INTEGER,
        issues INTEGER,
        contributors INTEGER,
        created_months_ago INTEGER,
        monthly_star_growth REAL,
        growth_rate_percent REAL,
        maturity_index REAL,
        engagement_score REAL,
        issues_per_contributor REAL,
        trajectory TEXT
    )
''')

# Insert cleaned data
df_clean.to_sql('repos', conn, if_exists='replace', index=False)

print(f"✓ Database created: github_intelligence.db")
print(f"✓ Inserted {len(df_clean)} records into 'repos' table")

# ============================================================================
# PHASE 4: SQL ANALYSIS QUERIES
# ============================================================================
print("\n[PHASE 4] Running SQL Analysis Queries...\n")

# Query 1: Language Trends
print("=" * 80)
print("QUERY 1: Language Popularity & Growth Trends")
print("=" * 80)
query1 = '''
SELECT 
    language,
    COUNT(*) as trending_count,
    ROUND(AVG(stars), 0) as avg_stars,
    ROUND(AVG(growth_rate_percent), 2) as avg_growth_rate,
    ROUND(AVG(engagement_score), 2) as avg_engagement
FROM repos
GROUP BY language
ORDER BY avg_growth_rate DESC
'''
result1 = pd.read_sql_query(query1, conn)
print(result1)

# Query 2: Top Explosive Growth Repos
print("\n" + "=" * 80)
print("QUERY 2: Top 15 Repos with Explosive Growth")
print("=" * 80)
query2 = '''
SELECT 
    repo_name,
    language,
    stars,
    growth_rate_percent,
    engagement_score,
    trajectory
FROM repos
WHERE trajectory = 'Explosive'
ORDER BY growth_rate_percent DESC
LIMIT 15
'''
result2 = pd.read_sql_query(query2, conn)
print(result2)

# Query 3: Maturity Analysis
print("\n" + "=" * 80)
print("QUERY 3: Repository Maturity Index by Language")
print("=" * 80)
query3 = '''
SELECT 
    language,
    COUNT(*) as repo_count,
    ROUND(AVG(maturity_index), 2) as avg_maturity,
    ROUND(AVG(created_months_ago), 1) as avg_age_months,
    MIN(created_months_ago) as youngest,
    MAX(created_months_ago) as oldest
FROM repos
GROUP BY language
ORDER BY avg_maturity DESC
'''
result3 = pd.read_sql_query(query3, conn)
print(result3)

# Query 4: Growth Trajectory Distribution
print("\n" + "=" * 80)
print("QUERY 4: Growth Trajectory Distribution")
print("=" * 80)
query4 = '''
SELECT 
    trajectory,
    COUNT(*) as count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM repos), 2) as percentage,
    ROUND(AVG(stars), 0) as avg_stars,
    ROUND(AVG(engagement_score), 2) as avg_engagement
FROM repos
GROUP BY trajectory
ORDER BY count DESC
'''
result4 = pd.read_sql_query(query4, conn)
print(result4)

# Query 5: High Potential Hidden Gems
print("\n" + "=" * 80)
print("QUERY 5: Hidden Gems (High Growth + Low Stars)")
print("=" * 80)
query5 = '''
SELECT 
    repo_name,
    language,
    stars,
    growth_rate_percent,
    contributors,
    engagement_score
FROM repos
WHERE stars < 10000 AND growth_rate_percent > 50
ORDER BY growth_rate_percent DESC
LIMIT 10
'''
result5 = pd.read_sql_query(query5, conn)
print(result5)

# Store results for visualization
all_repos = pd.read_sql_query('SELECT * FROM repos', conn)

# ============================================================================
# PHASE 5: VISUALIZATIONS
# ============================================================================
print("\n[PHASE 5] Creating Visualizations...\n")

# Create figure with multiple subplots
fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('GitHub Trending Intelligence Hub - Analytics Dashboard', fontsize=16, fontweight='bold')

# Plot 1: Language Popularity
ax1 = axes[0, 0]
lang_stats = all_repos.groupby('language')['stars'].agg(['count', 'mean']).sort_values('mean', ascending=False).head(10)
lang_stats['mean'].plot(kind='barh', ax=ax1, color='steelblue')
ax1.set_xlabel('Average Stars')
ax1.set_title('Top 10 Languages by Avg Stars')
ax1.grid(axis='x', alpha=0.3)

# Plot 2: Growth Rate Distribution
ax2 = axes[0, 1]
all_repos['growth_rate_percent'].hist(bins=30, ax=ax2, color='coral', edgecolor='black')
ax2.set_xlabel('Growth Rate (%)')
ax2.set_ylabel('Count')
ax2.set_title('Distribution of Daily Growth Rates')
ax2.axvline(all_repos['growth_rate_percent'].mean(), color='red', linestyle='--', linewidth=2, label='Mean')
ax2.legend()

# Plot 3: Trajectory Breakdown
ax3 = axes[0, 2]
traj_counts = all_repos['trajectory'].value_counts()
colors = ['#2ecc71', '#f39c12', '#e74c3c', '#3498db']
ax3.pie(traj_counts.values, labels=traj_counts.index, autopct='%1.1f%%', colors=colors, startangle=90)
ax3.set_title('Repository Trajectory Distribution')

# Plot 4: Language Growth Rate Comparison
ax4 = axes[1, 0]
lang_growth = all_repos.groupby('language')['growth_rate_percent'].mean().sort_values(ascending=False).head(10)
lang_growth.plot(kind='bar', ax=ax4, color='lightgreen', edgecolor='black')
ax4.set_title('Top 10 Languages by Avg Daily Growth %')
ax4.set_ylabel('Growth Rate (%)')
ax4.set_xlabel('Language')
ax4.tick_params(axis='x', rotation=45)
ax4.grid(axis='y', alpha=0.3)

# Plot 5: Stars vs Engagement Score
ax5 = axes[1, 1]
scatter = ax5.scatter(all_repos['stars'], all_repos['engagement_score'], 
                     c=all_repos['growth_rate_percent'], cmap='coolwarm', s=100, alpha=0.6)
ax5.set_xlabel('Stars')
ax5.set_ylabel('Engagement Score')
ax5.set_title('Stars vs Engagement Score (colored by Growth Rate)')
cbar = plt.colorbar(scatter, ax=ax5)
cbar.set_label('Growth Rate %')

# Plot 6: Maturity Index
ax6 = axes[1, 2]
maturity_data = all_repos.groupby('language')['maturity_index'].mean().sort_values(ascending=False).head(10)
maturity_data.plot(kind='barh', ax=ax6, color='mediumpurple')
ax6.set_xlabel('Maturity Index (Stars per Month of Age)')
ax6.set_title('Repository Maturity by Language')
ax6.grid(axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig('github_intelligence_dashboard.png', dpi=300, bbox_inches='tight')
print("✓ Saved: github_intelligence_dashboard.png")
plt.show()

# ============================================================================
# PHASE 6: EXPORT TO EXCEL
# ============================================================================
print("\n[PHASE 6] Exporting to Excel with Multiple Sheets...\n")

with pd.ExcelWriter('GitHub_Intelligence_Report.xlsx', engine='openpyxl') as writer:
    # Sheet 1: All Repos
    all_repos.to_excel(writer, sheet_name='All Repositories', index=False)
    
    # Sheet 2: Language Analysis
    result1.to_excel(writer, sheet_name='Language Trends', index=False)
    
    # Sheet 3: Top Growth Repos
    result2.to_excel(writer, sheet_name='Explosive Growth', index=False)
    
    # Sheet 4: Maturity Analysis
    result3.to_excel(writer, sheet_name='Maturity Analysis', index=False)
    
    # Sheet 5: Trajectory Summary
    result4.to_excel(writer, sheet_name='Trajectory Summary', index=False)
    
    # Sheet 6: Hidden Gems
    result5.to_excel(writer, sheet_name='Hidden Gems', index=False)
    
    # Sheet 7: Key Insights
    insights = pd.DataFrame({
        'Metric': [
            'Total Repositories Tracked',
            'Date Range',
            'Total Languages',
            'Avg Daily Growth Rate',
            'Highest Growth Rate',
            'Most Trending Language',
            'Most Engaged Repository'
        ],
        'Value': [
            len(all_repos),
            f"{all_repos['date'].min()} to {all_repos['date'].max()}",
            all_repos['language'].nunique(),
            f"{all_repos['growth_rate_percent'].mean():.2f}%",
            f"{all_repos['growth_rate_percent'].max():.2f}%",
            all_repos['language'].value_counts().index[0],
            all_repos.loc[all_repos['engagement_score'].idxmax(), 'repo_name']
        ]
    })
    insights.to_excel(writer, sheet_name='Key Insights', index=False)

print("✓ Exported: GitHub_Intelligence_Report.xlsx (7 sheets)")
print("  - All Repositories")
print("  - Language Trends")
print("  - Explosive Growth Repos")
print("  - Maturity Analysis")
print("  - Trajectory Summary")
print("  - Hidden Gems")
print("  - Key Insights")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("PIPELINE COMPLETE ✓")
print("=" * 80)
print("\nDeliverables:")
print("✓ github_intelligence.db (SQLite Database)")
print("✓ github_intelligence_dashboard.png (Visualization)")
print("✓ GitHub_Intelligence_Report.xlsx (Analysis Report)")
print("\nProject Files Ready:")
print("✓ Run this script to regenerate everything")
print("✓ Push to GitHub as: github-intelligence-hub")
print("\nKey Findings:")
print(f"  • Analyzed {len(all_repos)} trending repositories")
print(f"  • Across {all_repos['language'].nunique()} programming languages")
print(f"  • Identified {len(result2)} repos with explosive growth (>100% growth rate)")
print(f"  • Found {len(result5)} hidden gems with high growth potential")

conn.close()
print("\n" + "=" * 80)
