# Python Data & APIs — Sales Analysis Dashboard

A beginner-friendly Python project demonstrating data analysis with NumPy and Pandas, data cleaning, visualisation with Matplotlib and Seaborn, REST API requests, JSON processing, and report generation.

## Features

- Load the included CSV dataset or upload your own CSV.
- Preview rows, columns, and missing-value counts.
- Clean data with Pandas: standardise column names, remove duplicates, convert numeric/date fields, and handle missing values.
- Calculate total sales, total quantity, and average order value.
- Visualise product and regional sales.
- Download the cleaned dataset and a text analysis report.
- Fetch JSON data from the public JSONPlaceholder REST API using `requests`, then convert it into a Pandas DataFrame.

## Project structure

```text
python-data-apis-project/
├── app.py
├── data/
│   └── sample_sales.csv
├── src/
│   ├── __init__.py
│   ├── analysis.py
│   └── api_utils.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3.9 or newer
- Internet connection for the REST API demo

## Run locally

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Create and activate a virtual environment (recommended):

   **Windows**
   ```bash
   python -m venv venv
   venv\\Scripts\\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:

   ```bash
   streamlit run app.py
   ```

6. Open the local URL shown in the terminal (usually `http://localhost:8501`).

## REST API used

The API demo uses JSONPlaceholder:

`https://jsonplaceholder.typicode.com/posts`

The application sends an HTTP GET request, checks the response status, reads the JSON payload, and normalises it into a DataFrame. JSONPlaceholder is a free demo API and does not require an API key.

## CSV format for sales analysis

For the sales dashboard, an uploaded CSV should include these columns:

- `product`
- `quantity`
- `unit_price`
- `sales`

Optional columns include `order_id`, `order_date`, and `region`. If `sales` is absent but `quantity` and `unit_price` exist, the app calculates it.

## Learning outcomes

This project demonstrates:
- Python data handling and analysis with Pandas (and NumPy as a project dependency).
- Data cleaning and manipulation.
- Charts using Matplotlib and Seaborn.
- HTTP GET requests and JSON response processing.
- Building a small data analysis application and generating downloadable reports.

## Notes

- The included sales dataset is synthetic and created for educational demonstration.
- The REST API demo requires an internet connection.
- This is an educational project, not a production financial reporting system.
