# Smart Expense Tracker

A Python-based web application to track personal expenses, set monthly budgets, and analyze spending habits. Built with Streamlit for the frontend and a local JSON file for data persistence.

## Features

- **Expense Logging**: Add, view, and delete daily expenses.
- **Budget Management**: Set a monthly budget and track utilization. Includes visual warnings when approaching or exceeding the limit.
- **Data Visualization**: Category breakdown using Matplotlib donut charts.
- **Monthly Filtering**: Filter expenses and metrics by month and year.
- **Spending Insights**: Calculates the highest spending category and provides basic recommendations on how to cut costs.

## Prerequisites

- Python 3.10+
- pip

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/smart-expense-tracker.git
   cd smart-expense-tracker
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the App

Start the Streamlit server:
```bash
streamlit run app.py
```
The application will automatically open in your default web browser at `http://localhost:8501`.

## Tech Stack

- **Frontend/UI**: Streamlit
- **Data Handling**: Pandas
- **Charting**: Matplotlib
- **Storage**: Local JSON (`expenses.json`)
