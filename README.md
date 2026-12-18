# 📊 YouTube Analytics Dashboard

An end-to-end Data Analytics project using **Python, MySQL, SQL, and Power BI** to analyze YouTube trending videos, channel performance, views, likes, comments, and audience engagement.

## 📌 Project Overview

The YouTube Analytics Dashboard provides insights into trending videos across multiple countries. It helps analyze video popularity, identify top-performing channels, explore category-wise views, and understand engagement trends.

## 🎯 Project Objectives

- Analyze YouTube video performance.
- Identify the top 10 most viewed videos.
- Find the top-performing YouTube channels.
- Analyze views, likes, and comments.
- Understand video category distribution.
- Track views trends over time.
- Calculate and analyze engagement rates.

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data cleaning and preprocessing |
| Pandas | Data manipulation |
| MySQL | Database management |
| SQL | Data analysis and querying |
| Power BI | Dashboard and visualization |
| VS Code | Development environment |
| GitHub | Project version control |

## 📂 Project Structure

```text
YouTube-Analytics-Dashboard/
│
├── Dataset/
│   ├── Raw/
│   │   ├── Categories/
│   │   └── Videos/
│   │
│   └── Cleaned/
│
├── Python/
│   ├── etl_pipeline.py
│   ├── load_to_mysql.py
│   └── youtube_eda.py
│
├── SQL/
│   ├── create_database.sql
│   ├── create_tables.sql
│   ├── create_mysql_user.sql
│   ├── data_analysis.sql
│   └── sql_analysis_queries.sql
│
├── Images/
│   ├── calendar.webp
│   └── youtube_dashboard.png
│
└── README.md
```

## 📊 Dataset

The project uses the YouTube Trending Videos dataset containing video information from multiple countries.

**Dataset Source:** [YouTube Trending Videos Dataset – Kaggle](https://www.kaggle.com/datasets/datasnaek/youtube-new)

The dataset includes:
- Video ID
- Video Title
- Channel Title
- Category ID
- Trending Date
- Views
- Likes
- Dislikes
- Comment Count

**Note:** Large raw video CSV files are not included in this repository because they exceed GitHub's standard browser upload limit. Download them from Kaggle using the link above.

## ⚙️ Project Workflow

1. **Data Collection:** Download YouTube trending video datasets.
2. **Data Cleaning:** Use Python and Pandas to clean and preprocess the data.
3. **Data Analysis:** Perform Exploratory Data Analysis (EDA).
4. **Database Management:** Store the processed data in MySQL.
5. **SQL Analysis:** Execute SQL queries to extract useful insights.
6. **Visualization:** Connect MySQL to Power BI and create an interactive dashboard.

## 📈 Dashboard Preview

![YouTube Analytics Dashboard](Images/youtube_dashboard.png)

## 📌 Key Performance Indicators (KPIs)

- Total Channels
- Total Comments
- Total Likes
- Total Videos
- Total Views

## 📊 Dashboard Visualizations

- Video Categories Distribution – Donut Chart
- Views Trend Over Time – Line Chart
- Engagement Rate Trend – Line Chart
- Top 10 Most Viewed Videos – Table
- Top 10 Channels by Views – Bar Chart
- Category, Channel, and Date Filters

## 🔍 Key Insights

The dashboard helps identify:
- Most viewed YouTube videos.
- Top-performing channels.
- Popular video categories.
- Trends in video views over time.
- Engagement patterns across videos.

*Actual findings depend on the dataset loaded into Power BI.*

## 🚀 How to Run the Project

1. Clone this repository:

```bash
git clone https://github.com/Sarika1810/YouTube-Analytics-Dashboard.git
```

2. Open the project in VS Code.

3. Download the dataset from Kaggle.

4. Place the downloaded files in the appropriate `Dataset/Raw/` folders.

5. Install required Python libraries:

```bash
pip install pandas numpy mysql-connector-python matplotlib seaborn
```

6. Execute the Python scripts.

7. Run the SQL files in MySQL Workbench.

8. Connect the MySQL database to Power BI.

9. Open the Power BI dashboard and refresh the data.

## 👩‍💻 Author

**Sarika Khot**

Computer Engineering Student

- GitHub: [Sarika1810](https://github.com/Sarika1810)

---

⭐ If you find this project useful, consider giving it a star!
