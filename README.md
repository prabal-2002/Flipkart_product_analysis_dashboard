# Flipkart Product Analytics

<<<<<<< HEAD
An end-to-end e-commerce data analytics project focused on exploring Flipkart product data using Python, Pandas, MySQL, SQL, Power BI, and Streamlit.

## Project Overview

The project aims to analyze product listings, pricing patterns, discounts, customer ratings, brands, and category distribution to generate meaningful business insights.

## Project Objectives

- Clean and preprocess 20,000+ product records using Python and Pandas.
- Design and manage a relational database using MySQL 8.0.
- Perform SQL-based business analysis using aggregate functions, JOINs, subqueries, GROUP BY, and HAVING.
- Develop interactive dashboards and data visualizations.
- Identify product pricing, discount, rating, brand, and category trends.

## Technology Stack

- **Programming:** Python, SQL
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn, Power BI, Streamlit
- **Database:** MySQL 8.0
- **Tools:** Jupyter Notebook, MySQL Workbench, VS Code, Git, GitHub

## Project Structure

- `data/` – Raw and processed datasets
- `notebooks/` – Data cleaning and exploratory analysis
- `src/` – Reusable Python scripts
- `sql/` – Database scripts and business analysis queries
- `database/` – Database design and ER diagrams
- `streamlit_app/` – Interactive dashboard application
- `powerbi/` – Power BI project files
- `reports/` – Business analysis reports and insights
- `screenshots/` – Dashboard and project visuals
- `reference_docs/` – Supporting project documents

## Dashboard Preview

### Overview
![Overview Dashboard](screenshots/overview.png)

### Categories Analysis
![Categories Dashboard](screenshots/categories.png)

### Products Analysis
![Products Dashboard](screenshots/products.png)

### Sellers Analysis
![Sellers Dashboard](screenshots/sellers.png)

## Key Analysis Areas

1. Product listing analysis
2. Category and subcategory distribution
3. Brand-wise product analysis
4. Retail and discounted price analysis
5. Discount percentage analysis
6. Customer rating analysis
7. Data quality assessment

## Project Status


Currently in progress. SQL analysis, database design, Power BI assets, and Streamlit dashboard development are being completed incrementally.
=======
<p align="center">
  <img src="project-banner.svg" width="100%" alt="Flipkart Product Analytics Banner">
</p>

An end-to-end e-commerce analytics project exploring Flipkart product data to understand product categories, brands, pricing, discounts, seller patterns, and customer ratings.

> **Project status:** In progress

## Project Overview

This project demonstrates a practical data analytics workflow using a Flipkart product dataset containing 20,000+ records. It brings together data preparation, exploratory analysis, MySQL, Power BI, and an interactive Streamlit application.

The objective is to transform raw product data into meaningful analysis and communicate the results through dashboards and an interactive application.

## Dashboard Preview

### Power BI Dashboard

| Overview | Products |
|---|---|
| ![Power BI Overview](screenshots/overview.png) | ![Product Analysis](screenshots/products.png) |

| Category Analysis | Seller Analysis |
|---|---|
| ![Category Analysis](screenshots/category.png) | ![Seller Analysis](screenshots/seller.png) |

### Streamlit Application

| Application Overview | Category Analysis |
|---|---|
| ![Streamlit Overview](Flipkart_Streamlit/screenshots/overview.png) | ![Streamlit Categories](Flipkart_Streamlit/screenshots/categories.png) |

| Product Analysis | Seller Analysis |
|---|---|
| ![Streamlit Products](Flipkart_Streamlit/screenshots/products.png) | ![Streamlit Sellers](Flipkart_Streamlit/screenshots/sellers.png) |

## Business Questions

- Which product categories and brands have the largest representation?
- How do listed and discounted prices vary across categories?
- What discount patterns appear across products?
- How are customer ratings distributed?
- Which sellers have the largest product representation?
- What data quality issues should be considered before interpreting the results?

## Project Objectives

- Understand the dataset structure and assess data quality.
- Prepare product data for analysis.
- Store and query structured data using MySQL.
- Explore business questions using SQL and Python.
- Build visual summaries in Power BI.
- Provide an interactive way to explore analysis through Streamlit.

## Technology Stack

| Area | Tools |
|---|---|
| Programming | Python |
| Data manipulation | Pandas, NumPy |
| Database | MySQL 8.0 |
| Querying | SQL |
| Visualization | Power BI, Matplotlib, Seaborn |
| Interactive application | Streamlit |
| Development | Jupyter Notebook, Google Colab, VS Code |
| Version control | Git, GitHub |

## Repository Structure

```text
Flipkart-Product-Analytics/
├── project-banner.svg
├── data/
│   ├── raw/
│   │   └── flipkart_other_products.csv
│   └── processed/
│       └── flipkart_products_cleaned.xlsx
├── database/
│   ├── flipkart_ER_Diagram.png
│   └── flipkart_database_design.mwb
├── notebooks/
│   └── 01_Flipkart_Analysis.ipynb
├── powerbi/
│   └── flipkart_product_analytics.pbix
├── screenshots/
│   ├── overview.png
│   ├── products.png
│   ├── category.png
│   └── seller.png
├── Flipkart_Streamlit/
│   ├── app.py
│   ├── requirements.txt
│   ├── utils/
│   │   └── db_connection.py
│   └── screenshots/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Analysis Scope

1. **Data understanding and preparation** — inspect columns, data types, missing values, duplicates, and prepare the dataset.
2. **Exploratory data analysis** — explore category, brand, price, discount, rating, and seller patterns.
3. **SQL analysis** — answer business questions using filtering, aggregation, joins, subqueries, CTEs, and window functions where relevant.
4. **Reporting and application** — present analysis through Power BI and Streamlit.

## Running the Streamlit Application

1. Clone this repository.
2. Install the dependencies listed in `Flipkart_Streamlit/requirements.txt`.
3. Configure the required database settings using the example environment file.
4. Run the application from the project directory:

```bash
streamlit run Flipkart_Streamlit/app.py
```

Make sure your MySQL database is configured and accessible before launching the application.

## Current Progress

The repository includes the raw and processed data files, analysis notebook, database design assets, Power BI report, Streamlit application, and dashboard screenshots. Analysis and documentation are continuing to be refined.

## Future Improvements

- Document validated business findings and key metrics.
- Add detailed SQL scripts and reproducible setup instructions.
- Refine dashboard explanations and project documentation.
- Continue improving the Streamlit application.
>>>>>>> origin/main

## Author

**Nikhil Suryavanshi**

<<<<<<< HEAD
- GitHub: [Nikhil19904](https://github.com/Nikhil19904)
- LinkedIn: Add your LinkedIn profile URL
- Email: nikhilchohan2004@gmail.com
=======
- [GitHub](https://github.com/Nikhil19904)
- [LinkedIn](https://www.linkedin.com/in/nikhil19904/)

---

*Exploring data. Finding patterns. Communicating insights.*
>>>>>>> origin/main
