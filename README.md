# Business KPI Dashboard

An interactive Streamlit dashboard for the milestone **Business KPI Dashboard**.

## Dashboard KPIs
- Total Revenue
- Total Profit
- Number of Orders
- Average Order Value (AOV)
- Profit Margin

## Interactive analysis
- Filter by order date, region, product category, and sales channel.
- View monthly revenue and profit trends.
- Compare revenue by category and region.
- Explore revenue share by sales channel.
- Review the top 10 products by revenue.
- Inspect and download the filtered records as CSV.

## Project structure
```text
business-kpi-dashboard/
├── app.py
├── requirements.txt
├── data/
│   └── business_sales.csv
└── README.md
```

## Run on Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Run on macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The dashboard opens in your browser (usually at `http://localhost:8501`).

## Dataset
`data/business_sales.csv` contains synthetic sample order records with dates, customer IDs, regions, categories, products, sales channels, quantities, prices, discounts, sales, and profit. It is for demonstration and learning only, not real business data.

To use your own dataset, replace the CSV and update the column names and KPI calculations in `app.py`. Keep private or sensitive information out of public GitHub repositories.

## Push to GitHub
Create an empty repository on GitHub. From this folder, run:
```bash
git init
git add .
git commit -m "Create business KPI dashboard"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the example remote with your repository URL.
