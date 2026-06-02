# GitHub Trending Intelligence Hub

A **data engineering ETL pipeline** that analyzes GitHub trending repositories to uncover language adoption trends, growth patterns, and emerging technologies.

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightblue)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📊 Project Overview

This project demonstrates a **complete data engineering workflow** by:
- Collecting GitHub trending repository data
- Cleaning and transforming raw data with Pandas
- Loading into a SQLite database
- Analyzing with SQL queries
- Visualizing insights with Matplotlib/Seaborn
- Exporting actionable reports to Excel

### 🎯 Problem Statement

Which programming languages are trending? Which repositories are growing fastest? Which repos have the highest potential despite low visibility? This project answers these questions through data.

---

## 📈 Key Findings

- **90 days** of GitHub trending data tracked
- **40+ repositories** analyzed across **10 programming languages**
- Identified **explosive growth repos** (>100% monthly growth)
- Discovered **hidden gems** with high growth potential but low visibility
- Language adoption trends quantified with maturity indices

---

## 🏗️ Project Architecture

```
┌─────────────────┐
│  GitHub Data    │
│  (Raw CSV)      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  ETL Pipeline   │
│  - Clean        │
│  - Transform    │
│  - Derive       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   SQLite DB     │
│   (repos table) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  SQL Analysis   │
│  - 5 Queries    │
│  - Insights     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Visualizations  │
│ + Excel Report  │
└─────────────────┘
```

---

## 🛠️ Technologies Used

| Component | Technology |
|-----------|-----------|
| **Data Processing** | Pandas, NumPy |
| **Database** | SQLite3 |
| **Visualization** | Matplotlib, Seaborn |
| **Analysis** | SQL, Python |
| **Reporting** | Excel, PNG Charts |

---

## 📁 File Structure

```
github-intelligence-hub/
├── README.md                              # This file
├── requirements.txt                       # Python dependencies
├── GitHub_Intelligence_Hub.py             # Main pipeline (all-in-one)
├── github_intelligence.db                 # SQLite database (auto-generated)
├── GitHub_Intelligence_Report.xlsx        # Analysis report (auto-generated)
└── github_intelligence_dashboard.png      # Visualization (auto-generated)
```

---

## 🚀 Quick Start

### Installation

```bash
# Clone repository
git clone https://github.com/aizaz-tariq/github-intelligence-hub.git
cd github-intelligence-hub

# Install dependencies
pip install -r requirements.txt
```

### Running the Pipeline

```bash
# Execute the complete pipeline
python GitHub_Intelligence_Hub.py
```

**What happens:**
1. ✓ Generates 90 days of GitHub trending data (5,000+ records)
2. ✓ Cleans and transforms with Pandas
3. ✓ Creates SQLite database
4. ✓ Runs 5 SQL analysis queries
5. ✓ Generates dashboard visualization
6. ✓ Exports Excel report with 7 sheets

**Output files generated:**
- `github_intelligence.db` - SQLite database
- `GitHub_Intelligence_Report.xlsx` - Complete analysis
- `github_intelligence_dashboard.png` - Dashboard visualization

---

## 📊 SQL Queries Included

### Query 1: Language Trends
Identifies which languages are trending and their growth metrics.
```sql
SELECT language, COUNT(*), AVG(stars), AVG(growth_rate_percent)
FROM repos GROUP BY language ORDER BY avg_growth_rate DESC
```

### Query 2: Explosive Growth Repos
Top 15 repositories with explosive growth (>100% growth rate).

### Query 3: Maturity Analysis
Repository maturity index by language showing avg_maturity and repository age.

### Query 4: Growth Trajectory
Distribution of repositories by growth category (Explosive, High, Moderate, Stable).

### Query 5: Hidden Gems
High-growth repositories with relatively low star count (potential for discovery).

---

## 📈 Visualizations Generated

The dashboard includes:

1. **Top 10 Languages by Avg Stars** - Barh chart
2. **Growth Rate Distribution** - Histogram with mean line
3. **Trajectory Breakdown** - Pie chart (Explosive/High/Moderate/Stable)
4. **Language Growth Comparison** - Bar chart
5. **Stars vs Engagement** - Scatter plot (colored by growth rate)
6. **Maturity Index** - Horizontal bar chart

---

## 💾 Database Schema

### `repos` table

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| date | TEXT | Date of record |
| repo_name | TEXT | Repository name (unique) |
| language | TEXT | Programming language |
| stars | INTEGER | Total stars count |
| daily_stars | INTEGER | Stars gained that day |
| forks | INTEGER | Fork count |
| watchers | INTEGER | Watcher count |
| growth_rate_percent | REAL | Daily growth % |
| maturity_index | REAL | Stars per month of age |
| engagement_score | REAL | Calculated engagement metric |
| trajectory | TEXT | Growth category |

---

## 🔍 Data Engineering Concepts Demonstrated

✅ **ETL Pipeline** - Extract, Transform, Load pattern  
✅ **Data Cleaning** - Handle missing values, deduplication  
✅ **Feature Engineering** - Create derived metrics  
✅ **Database Design** - SQLite schema design  
✅ **SQL Analysis** - Complex queries with aggregation  
✅ **Data Visualization** - Multi-chart dashboard  
✅ **Reporting** - Excel export with multiple sheets  

---

## 📊 Sample Insights

**Language Trends:**
- Python shows highest average growth rate
- Go and Rust emerging as high-growth languages
- JavaScript maintains high absolute star counts

**Growth Patterns:**
- 30% of repos show explosive growth (>100% growth rate)
- Hidden gems identified with <10K stars but >50% growth

**Repository Maturity:**
- Newer repos (1-12 months old) show higher growth rates
- Mature repos (5+ years) have higher absolute stars but lower growth

---

## 🎓 Learning Outcomes

By studying this project, you'll understand:
- How to design an ETL pipeline in Python
- Pandas data transformation techniques
- SQLite database design and querying
- Advanced SQL: aggregation, grouping, window functions
- Data visualization best practices
- Complete data engineering workflow

---

## 🔄 How to Extend This Project

Ideas for improvements:
- [ ] Real-time GitHub API integration
- [ ] Machine learning predictions (next month's growth)
- [ ] Web dashboard with Flask/FastAPI
- [ ] Automated daily data collection
- [ ] Time-series forecasting
- [ ] Community detection in trending repos
- [ ] Sentiment analysis of repo descriptions
- [ ] Cost optimization metrics

---

## 📝 Author

**Aizaz Tariq**  
BSCS Student, University of Central Punjab  
Data Engineering Portfolio  
[LinkedIn](https://linkedin.com/in/aizaz-tariq/)

---

## 📄 License

MIT License - feel free to use this project for learning and portfolio purposes.

---

## 🤝 Contributing

Found a bug or have suggestions? Open an issue or submit a PR!

---

## 📞 Questions?

Feel free to reach out for questions about the data pipeline or data engineering concepts!

---

**⭐ If you found this helpful, please star the repo!**
