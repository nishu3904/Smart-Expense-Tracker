# 💰 Smart Expense Tracker with Insights

A professional Streamlit-based expense tracking dashboard with automatic insights,
budget alerts, and actionable spending reduction suggestions.

---

## Features

| Feature | Description |
|---------|-------------|
| **CRUD Operations** | Add, view, update, and delete expenses with persistent JSON storage |
| **Category Pie Chart** | Modern donut chart with professional color palette |
| **Hero Metrics** | Total spent, remaining budget, highest category, average per transaction |
| **Budget Alerts** | ⚠️ Warning at 80 % usage, 🚨 Critical alert at 100 % |
| **Smart Insights** | Auto-detects highest spending category and explains its impact |
| **Action Plans** | Dynamic, category-specific reduction suggestions |
| **Month/Year Filter** | Browse expenses across any period |

---

## Quick Start

### 1. Prerequisites

- Python 3.10 or newer
- pip

### 2. Install Dependencies

```bash
cd smart-expense-tracker
pip install -r requirements.txt
```

### 3. Run the App

```bash
streamlit run app.py
```

The dashboard will open at [http://localhost:8501](http://localhost:8501).

---

## Project Structure

```
smart-expense-tracker/
├── app.py              # Main Streamlit dashboard
├── data_handler.py     # Modular CRUD + budget operations
├── expenses.json       # Auto-created persistent data store
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## Usage

1. **Set a Budget** — Enter your monthly budget in the sidebar.
2. **Add Expenses** — Fill in the amount, category, description, and date, then click *Add Expense*.
3. **View Insights** — The main panel updates in real-time with charts, metrics, and suggestions.
4. **Delete Expenses** — Select an expense from the sidebar dropdown and click *Delete Selected*.

---

## Tech Stack

- **Python 3.10+**
- **Streamlit** — interactive dashboard framework
- **Matplotlib** — data visualization
- **JSON** — lightweight persistent storage

---

## License

MIT — free for personal and commercial use.
