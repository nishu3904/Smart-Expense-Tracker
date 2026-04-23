"""
app.py
======
Smart Expense Tracker with Insights — Streamlit Dashboard.
Professional BI-style interface with automatic insights,
budget alerts, and actionable reduction suggestions.
"""

import calendar
from datetime import datetime

import matplotlib
import matplotlib.pyplot as plt
import streamlit as st

import data_handler as dh

# ---------------------------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Smart Expense Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom CSS — clean, minimalist BI aesthetic
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    /* ===== DARK BASE ===== */
    .stApp { background: #0d1117 !important; }
    .stApp > header { background: transparent !important; }

    /* ===== SIDEBAR ===== */
    section[data-testid="stSidebar"] {
        background: #010409 !important;
        border-right: 1px solid rgba(255,255,255,0.06) !important;
        box-shadow: none !important;
    }
    section[data-testid="stSidebar"] * { color: #c9d1d9; }
    section[data-testid="stSidebar"] .stNumberInput input,
    section[data-testid="stSidebar"] .stSelectbox select,
    section[data-testid="stSidebar"] .stTextInput input {
        background: #161b22 !important; color: #e6edf3 !important;
        border-color: rgba(255,255,255,0.1) !important;
    }
    section[data-testid="stSidebar"] label { color: #8b949e !important; }

    .sidebar-brand { text-align: center; padding: 10px 0 6px; }
    .sidebar-brand .sb-title {
        font-size: 1.2rem; font-weight: 700; color: #e6edf3;
        margin: 0; letter-spacing: -0.3px;
    }
    .sidebar-brand .sb-sub {
        font-size: 0.68rem; color: #484f58;
        letter-spacing: 2.5px; text-transform: uppercase; margin-top: 4px;
    }
    .sidebar-divider {
        height: 1px; background: rgba(255,255,255,0.06);
        margin: 14px 0; border: none;
    }
    .sidebar-section-label {
        font-size: 0.65rem; font-weight: 600; text-transform: uppercase;
        letter-spacing: 1.2px; color: #484f58; margin: 4px 0 10px;
    }

    /* ===== INPUTS (GLOBAL DARK) ===== */
    .stTextInput input, .stNumberInput input, .stSelectbox > div > div,
    .stDateInput input, [data-baseweb="select"] {
        background: #161b22 !important; color: #e6edf3 !important;
        border-color: rgba(255,255,255,0.1) !important;
    }
    [data-baseweb="select"] * { color: #e6edf3 !important; }
    .stButton > button {
        background: #21262d !important; color: #e6edf3 !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 8px; font-weight: 600; transition: all 0.15s ease;
    }
    .stButton > button:hover {
        background: #30363d !important; border-color: #58a6ff !important;
    }
    .stFormSubmitButton > button {
        background: linear-gradient(135deg, #1f6feb, #388bfd) !important;
        color: #ffffff !important; border: none !important;
    }
    .stFormSubmitButton > button:hover { opacity: 0.88 !important; }

    /* ===== MAIN PANEL BG ===== */
    .stMain, [data-testid="stMainBlockContainer"] { background: #0d1117 !important; }

    /* ===== KPI CARDS ===== */
    .metric-card {
        background: #161b22;
        border-radius: 14px; padding: 22px 24px; min-height: 148px;
        border: 1px solid rgba(255,255,255,0.07);
        box-shadow: 0 1px 3px rgba(0,0,0,0.4);
        transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
        position: relative; overflow: hidden;
        display: flex; flex-direction: column; justify-content: center;
    }
    .metric-card::before {
        content: ''; position: absolute; top: 0; left: 0; right: 0; height: 2px;
        opacity: 0; transition: opacity 0.2s ease;
    }
    .mc-blue::before  { background: linear-gradient(90deg,#388bfd,#79c0ff); }
    .mc-green::before { background: linear-gradient(90deg,#3fb950,#56d364); }
    .mc-amber::before { background: linear-gradient(90deg,#d29922,#e3b341); }
    .mc-purple::before{ background: linear-gradient(90deg,#8b949e,#bc8cff); }
    .metric-card:hover { transform: translateY(-3px); box-shadow: 0 8px 32px rgba(0,0,0,0.5); border-color: rgba(255,255,255,0.14); }
    .metric-card:hover::before { opacity: 1; }

    .metric-icon {
        width: 38px; height: 38px; border-radius: 10px;
        display: flex; align-items: center; justify-content: center;
        font-size: 1.1rem; margin-bottom: 14px;
    }
    .mi-blue   { background: rgba(56,139,253,0.12); }
    .mi-green  { background: rgba(63,185,80,0.12);  }
    .mi-amber  { background: rgba(210,153,34,0.12); }
    .mi-purple { background: rgba(188,140,255,0.12);}

    .metric-label {
        font-size: 0.65rem; font-weight: 600; text-transform: uppercase;
        letter-spacing: 1px; color: #484f58; margin-bottom: 8px;
    }
    .metric-value { font-size: 1.6rem; font-weight: 700; color: #e6edf3; line-height: 1.2; }
    .metric-sub   { font-size: 0.72rem; color: #6e7681; margin-top: 4px; }

    /* ===== SECTION LABELS ===== */
    .main-section-label {
        font-size: 0.75rem; font-weight: 600; text-transform: uppercase;
        letter-spacing: 1.2px; color: #8b949e; margin: 28px 0 16px;
    }

    /* ===== BUDGET BAR ===== */
    .budget-bar-container {
        background: #161b22; border-radius: 14px; padding: 18px 22px;
        border: 1px solid rgba(255,255,255,0.07);
        box-shadow: 0 1px 3px rgba(0,0,0,0.4); margin-bottom: 18px;
    }
    .budget-bar-header {
        display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px;
    }
    .budget-bar-title { font-size: 0.78rem; font-weight: 600; color: #8b949e; }
    .budget-bar-pct {
        font-size: 0.72rem; font-weight: 700; padding: 3px 12px; border-radius: 20px;
    }
    .budget-bar-bg {
        background: #21262d; border-radius: 10px; height: 10px;
        overflow: hidden; position: relative;
    }
    .budget-bar-fill {
        height: 100%; border-radius: 10px;
        transition: width 0.5s cubic-bezier(0.4,0,0.2,1);
        position: relative; overflow: hidden;
    }
    .budget-bar-fill::after {
        content: ''; position: absolute; top: 0; left: 0; right: 0; bottom: 0;
        background: linear-gradient(90deg,rgba(255,255,255,0.1) 0%,rgba(255,255,255,0) 60%);
    }
    .budget-bar-legend {
        display: flex; justify-content: space-between;
        margin-top: 8px; font-size: 0.65rem; color: #484f58;
    }

    /* ===== ALERT BANNERS ===== */
    .budget-warning {
        background: rgba(210,153,34,0.1); border: 1px solid rgba(210,153,34,0.3);
        border-radius: 10px; padding: 14px 18px; margin-bottom: 12px;
    }
    .budget-warning .bw-title { font-weight: 600; color: #e3b341; font-size: 0.84rem; }
    .budget-warning .bw-body  { color: #b08800; font-size: 0.8rem; margin-top:3px; }

    .budget-critical {
        background: rgba(248,81,73,0.1); border: 1px solid rgba(248,81,73,0.3);
        border-radius: 10px; padding: 14px 18px; margin-bottom: 12px;
    }
    .budget-critical .bc-title { font-weight: 600; color: #f85149; font-size: 0.84rem; }
    .budget-critical .bc-body  { color: #c73b3b; font-size: 0.8rem; margin-top:3px; }

    /* ===== INSIGHT CARDS ===== */
    .insight-card {
        background: rgba(56,139,253,0.07); border: 1px solid rgba(56,139,253,0.18);
        border-radius: 10px; padding: 14px 18px; margin-bottom: 10px;
    }
    .insight-card .insight-title { font-weight: 600; color: #79c0ff; font-size: 0.8rem; margin-bottom: 4px; }
    .insight-card .insight-body  { color: #8b949e; font-size: 0.8rem; line-height: 1.55; }
    .insight-card .insight-body b { color: #c9d1d9; }

    /* ===== ACTION PLAN ===== */
    .action-plan {
        background: rgba(63,185,80,0.07); border: 1px solid rgba(63,185,80,0.2);
        border-radius: 10px; padding: 14px 18px; margin-top: 8px;
    }
    .action-plan .ap-title { font-weight: 600; color: #3fb950; font-size: 0.84rem; margin-bottom: 8px; }
    .action-plan .ap-body  { color: #7ee787; font-size: 0.78rem; line-height: 1.7; }

    /* ===== DATAFRAME ===== */
    .stDataFrame { border-radius: 10px !important; overflow: hidden !important; }
    .stDataFrame thead th { background: #21262d !important; color: #8b949e !important; }
    .stDataFrame tbody tr { background: #161b22 !important; }
    .stDataFrame tbody tr:hover { background: #1c2128 !important; }
    .stDataFrame tbody td { color: #c9d1d9 !important; border-color: rgba(255,255,255,0.05) !important; }

    /* ===== INFO BOX ===== */
    .stAlert { background: #161b22 !important; border-color: rgba(255,255,255,0.08) !important; color: #8b949e !important; }

    /* ===== SCROLLBAR ===== */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #0d1117; }
    ::-webkit-scrollbar-thumb { background: #21262d; border-radius: 3px; }

    footer { visibility: hidden; }
    .app-footer {
        text-align: center; padding: 28px 0 12px;
        font-size: 0.68rem; color: #30363d; letter-spacing: 0.8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Reduction Suggestion Engine
# ---------------------------------------------------------------------------
REDUCTION_TIPS: dict[str, list[str]] = {
    "Food": [
        "🍳 Try meal prepping on Sundays to cut weekday food costs by ~30 %.",
        "🛒 Switch to a weekly grocery list and avoid impulse purchases.",
        "☕ Brew coffee at home — a daily café habit can cost ₹3,000+/month.",
    ],
    "Transport": [
        "🚌 Use public transit 2–3 days/week to reduce fuel & ride-share costs.",
        "🚗 Carpool with colleagues for recurring commute routes.",
        "🚲 For trips under 3 km, consider walking or cycling.",
    ],
    "Entertainment": [
        "🎬 Replace one outing per week with a free activity (park, library).",
        "📺 Audit streaming subscriptions — cancel any you haven't used in 30 days.",
        "🎮 Set a monthly entertainment cap and track it separately.",
    ],
    "Shopping": [
        "📋 Follow the 48-hour rule: wait 2 days before any non-essential purchase.",
        "🏷️ Unsubscribe from promotional emails that trigger impulse buys.",
        "♻️ Try a 'no-buy' challenge for one category each month.",
    ],
    "Bills": [
        "📞 Negotiate or switch utility/telecom providers for better rates.",
        "⚡ Reduce electricity usage with timers and energy-efficient appliances.",
        "📑 Review recurring subscriptions and eliminate unused ones.",
    ],
    "Health": [
        "🏋️ Consider a home workout routine instead of an expensive gym membership.",
        "💊 Ask your doctor about generic medication alternatives.",
        "🍎 Invest in preventive care — it's cheaper than treatments long-term.",
    ],
    "Education": [
        "📚 Use free/open-source learning platforms (Coursera audits, Khan Academy).",
        "📖 Borrow books from libraries instead of buying new copies.",
        "🤝 Form study groups to share resource costs.",
    ],
}

DEFAULT_TIPS = [
    "📊 Track every expense — awareness alone reduces spending by ~15 %.",
    "🎯 Set category-specific limits to contain overflows.",
    "🔄 Review your spending weekly, not just monthly.",
]

CATEGORY_OPTIONS = [
    "Food",
    "Transport",
    "Entertainment",
    "Shopping",
    "Bills",
    "Health",
    "Education",
    "Other",
]

# ---------------------------------------------------------------------------
# Helper: render metric card
# ---------------------------------------------------------------------------


def metric_card(
    label: str, value: str, sub: str = "",
    icon: str = "", color: str = "blue",
) -> str:
    """Return HTML for a metric card with icon and color accent."""
    sub_html = f'<div class="metric-sub">{sub}</div>' if sub else ""
    icon_html = (
        f'<div class="metric-icon mi-{color}">{icon}</div>' if icon else ""
    )
    return (
        f'<div class="metric-card mc-{color}">'
        f"{icon_html}"
        f'<div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div>'
        f"{sub_html}"
        f"</div>"
    )


# ===================================================================
# SIDEBAR — Inputs
# ===================================================================

with st.sidebar:
    st.markdown(
        '<div class="sidebar-brand">'
        '<div class="sb-title">💰 Smart Expense Tracker</div>'
        '<div class="sb-sub">Track · Analyse · Optimise</div>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown("---")

    # ---- Month / Year Selector ----
    st.markdown('<div class="sidebar-section-label">📅 Period</div>', unsafe_allow_html=True)
    now = datetime.now()
    col_y, col_m = st.columns(2)
    with col_y:
        sel_year = st.selectbox(
            "Year",
            list(range(now.year - 2, now.year + 2)),
            index=2,
            label_visibility="collapsed",
        )
    with col_m:
        sel_month = st.selectbox(
            "Month",
            list(range(1, 13)),
            index=now.month - 1,
            format_func=lambda m: calendar.month_abbr[m],
            label_visibility="collapsed",
        )

    st.markdown("---")

    # ---- Budget Setting ----
    st.markdown('<div class="sidebar-section-label">🎯 Monthly Budget</div>', unsafe_allow_html=True)
    current_budget = dh.get_budget()
    new_budget = st.number_input(
        "Set budget (₹)",
        min_value=0.0,
        value=current_budget,
        step=500.0,
        format="%.2f",
        label_visibility="collapsed",
    )
    if new_budget != current_budget:
        dh.set_budget(new_budget)
        current_budget = new_budget

    st.markdown("---")

    # ---- Add Expense Form ----
    st.markdown('<div class="sidebar-section-label">➕ Add Expense</div>', unsafe_allow_html=True)
    with st.form("add_expense_form", clear_on_submit=True):
        exp_amount = st.number_input(
            "Amount (₹)", min_value=0.01, step=10.0, format="%.2f"
        )
        exp_category = st.selectbox("Category", CATEGORY_OPTIONS)
        exp_description = st.text_input("Description", max_chars=120)
        exp_date = st.date_input("Date", value=now.date())
        submitted = st.form_submit_button("Add Expense", use_container_width=True)

        if submitted:
            dh.add_expense(
                amount=exp_amount,
                category=exp_category,
                description=exp_description,
                date=exp_date.isoformat(),
            )
            st.toast("✅ Expense saved successfully!", icon="💰")
            st.rerun()

    st.markdown("---")

    # ---- Delete Expense ----
    st.markdown('<div class="sidebar-section-label">🗑️ Remove Expense</div>', unsafe_allow_html=True)
    all_expenses = dh.get_all_expenses()
    if all_expenses:
        delete_options = {
            f"{e['date']} | {e['category']} | ₹{e['amount']:.2f} — {e['description'][:30]}": e["id"]
            for e in all_expenses[:30]  # show most recent 30
        }
        selected_del = st.selectbox(
            "Select expense",
            options=list(delete_options.keys()),
            label_visibility="collapsed",
        )
        if st.button("Delete Selected", use_container_width=True):
            dh.delete_expense(delete_options[selected_del])
            st.toast("🗑️ Expense removed.", icon="✅")
            st.rerun()
    else:
        st.caption("No expenses to delete.")


# ===================================================================
# MAIN PANEL — Dashboard
# ===================================================================

st.markdown(
    "<h2 style='font-weight:700; color:#e6edf3; margin-bottom:0; font-size:1.55rem;'>"
    "📊 Expense Dashboard"
    "</h2>",
    unsafe_allow_html=True,
)
st.markdown(
    f"<p style='font-size:0.8rem; color:#484f58; margin-top:3px;'>"
    f"Viewing <b style='color:#8b949e;'>{calendar.month_name[sel_month]} {sel_year}</b>"
    f"&nbsp;&nbsp;·&nbsp;&nbsp;"
    f"Budget <b style='color:#8b949e;'>₹{current_budget:,.2f}</b></p>",
    unsafe_allow_html=True,
)
st.markdown("")

# ---- Filtered Data ----
month_expenses = dh.get_expenses_by_month(sel_year, sel_month)
total_spent = dh.get_total_spending(month_expenses)
cat_totals = dh.get_category_totals(month_expenses)
num_transactions = len(month_expenses)

# ---- Hero Metrics Row ----
c1, c2, c3, c4 = st.columns(4)

# Compute KPI values
remaining = max(current_budget - total_spent, 0) if current_budget else 0
top_cat = next(iter(cat_totals), "—")
top_cat_val = cat_totals.get(top_cat, 0)

# Avg daily: total divided by days elapsed in selected month
if sel_year == now.year and sel_month == now.month:
    days_elapsed = max(now.day, 1)
else:
    days_elapsed = calendar.monthrange(sel_year, sel_month)[1]
avg_daily = round(total_spent / days_elapsed, 2) if total_spent else 0

with c1:
    st.markdown(
        metric_card(
            "Total Spent", f"₹{total_spent:,.2f}",
            f"{num_transactions} transactions", icon="💸", color="blue",
        ),
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        metric_card(
            "Budget Remaining",
            f"₹{remaining:,.2f}" if current_budget else "—",
            "of ₹{:,.2f}".format(current_budget) if current_budget else "No budget set",
            icon="🎯", color="green",
        ),
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        metric_card(
            "Avg Daily Spend", f"₹{avg_daily:,.2f}",
            f"over {days_elapsed} days", icon="📅", color="amber",
        ),
        unsafe_allow_html=True,
    )
with c4:
    st.markdown(
        metric_card(
            "Top Category", top_cat,
            f"₹{top_cat_val:,.2f}" if top_cat != "—" else "",
            icon="🏷️", color="purple",
        ),
        unsafe_allow_html=True,
    )

st.markdown("")

# ---- Conditional Budget Progress Bar & Alerts ----
if current_budget > 0:
    actual_pct = total_spent / current_budget * 100
    bar_pct = min(actual_pct, 100)

    # Dynamic color: Green → Orange → Red
    if actual_pct < 60:
        bar_color = "linear-gradient(90deg,#238636,#3fb950)"
        badge_bg = "rgba(63,185,80,0.15)"
        badge_color = "#3fb950"
        status_label = "On Track"
    elif actual_pct < 80:
        bar_color = "linear-gradient(90deg,#9e6a03,#d29922)"
        badge_bg = "rgba(210,153,34,0.15)"
        badge_color = "#e3b341"
        status_label = "Moderate"
    elif actual_pct < 100:
        bar_color = "linear-gradient(90deg,#bd561d,#f0883e)"
        badge_bg = "rgba(240,136,62,0.15)"
        badge_color = "#f0883e"
        status_label = "Caution"
    else:
        bar_color = "linear-gradient(90deg,#b11a04,#f85149)"
        badge_bg = "rgba(248,81,73,0.15)"
        badge_color = "#f85149"
        status_label = "Over Budget"

    st.markdown(
        f'<div class="budget-bar-container">'
        f'<div class="budget-bar-header">'
        f'<span class="budget-bar-title">📊 Budget Utilisation</span>'
        f'<span class="budget-bar-pct" style="background:{badge_bg}; color:{badge_color};">{actual_pct:.1f}% · {status_label}</span>'
        f'</div>'
        f'<div class="budget-bar-bg">'
        f'<div class="budget-bar-fill" style="width:{bar_pct}%; background:{bar_color};"></div>'
        f'</div>'
        f'<div class="budget-bar-legend">'
        f'<span>₹0</span>'
        f'<span>₹{current_budget / 2:,.0f}</span>'
        f'<span>₹{current_budget:,.0f}</span>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    if actual_pct >= 100:
        over = total_spent - current_budget
        st.markdown(
            '<div class="budget-critical">'
            '<div class="bc-title">🚨 Budget Exceeded</div>'
            f'<div class="bc-body">You have overspent by <b>₹{over:,.2f}</b>. '
            f"Review your expenses immediately and cut non-essential spending.</div>"
            "</div>",
            unsafe_allow_html=True,
        )
    elif actual_pct >= 80:
        st.markdown(
            '<div class="budget-warning">'
            '<div class="bw-title">⚠️ Approaching Budget Limit</div>'
            f'<div class="bw-body">You\'ve used <b>{actual_pct:.1f} %</b> of your '
            f"monthly budget. Consider slowing discretionary spending.</div>"
            "</div>",
            unsafe_allow_html=True,
        )

st.markdown("")

# ===================================================================
# Charts & Insights — Two-column layout
# ===================================================================

col_chart, col_insights = st.columns([3, 2], gap="large")

# ---- Pie Chart ----
with col_chart:
    st.markdown('<div class="main-section-label">📊 Category Breakdown</div>', unsafe_allow_html=True)

    if cat_totals:
        # Modern color palette
        palette = [
            "#4f6ef7", "#10b981", "#f59e0b", "#ef4444",
            "#8b5cf6", "#ec4899", "#06b6d4", "#84cc16",
            "#f97316", "#6366f1",
        ]

        matplotlib.rcParams.update({
            "font.family": "sans-serif",
            "font.size": 11,
            "text.color": "#c9d1d9",
        })

        fig, ax = plt.subplots(figsize=(6, 5), facecolor="#161b22")
        fig.patch.set_facecolor("#161b22")
        ax.set_facecolor("#161b22")

        values = list(cat_totals.values())
        labels = list(cat_totals.keys())
        colors = palette[: len(cat_totals)]

        # Donut chart
        wedges, texts, autotexts = ax.pie(
            values,
            labels=None,
            autopct="%1.1f%%",
            startangle=140,
            colors=colors,
            pctdistance=0.82,
            wedgeprops={"linewidth": 2.5, "edgecolor": "#161b22", "width": 0.42},
        )
        for t in autotexts:
            t.set_fontsize(8.5)
            t.set_fontweight(600)
            t.set_color("#e6edf3")

        ax.text(0, 0.06, f"₹{total_spent:,.0f}",
            ha="center", va="center", fontsize=18, fontweight=700, color="#e6edf3")
        ax.text(0, -0.12, "Total",
            ha="center", va="center", fontsize=10, fontweight=500, color="#6e7681")

        legend = ax.legend(
            wedges, [f"{l}  ₹{v:,.0f}" for l, v in zip(labels, values)],
            loc="lower center", bbox_to_anchor=(0.5, -0.12),
            ncols=min(len(labels), 3), fontsize=9, frameon=False,
            handlelength=1.2, handleheight=1.2, columnspacing=1.5,
        )
        for text in legend.get_texts():
            text.set_color("#8b949e")

        ax.set_title(
            f"{calendar.month_name[sel_month]} {sel_year}",
            fontsize=14, fontweight=700, color="#e6edf3", pad=18,
        )
        fig.tight_layout(pad=1.2)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    else:
        st.info("No expenses recorded for this period. Add one from the sidebar →")

# ---- Insights Panel ----
with col_insights:
    st.markdown('<div class="main-section-label">💡 Smart Insights</div>', unsafe_allow_html=True)

    if cat_totals:
        # 1. Highest category insight
        st.markdown(
            '<div class="insight-card">'
            '<div class="insight-title">📌 Top Spending Category</div>'
            f'<div class="insight-body"><b>{top_cat}</b> accounts for '
            f"<b>₹{top_cat_val:,.2f}</b> "
            f"({top_cat_val / total_spent * 100:.1f} % of total). "
            f"Focus optimisation efforts here for maximum impact.</div>"
            "</div>",
            unsafe_allow_html=True,
        )

        # 2. Category count insight
        st.markdown(
            '<div class="insight-card">'
            '<div class="insight-title">📂 Spread Across Categories</div>'
            f'<div class="insight-body">Spending is distributed across '
            f"<b>{len(cat_totals)}</b> categories. "
            + (
                "Consider consolidating to simplify tracking."
                if len(cat_totals) > 5
                else "Good focus — easier to manage."
            )
            + "</div></div>",
            unsafe_allow_html=True,
        )

        # 3. Action Plan
        tips = REDUCTION_TIPS.get(top_cat, DEFAULT_TIPS)
        tips_html = "".join(f"<div style='margin-bottom:6px;'>{t}</div>" for t in tips)
        st.markdown(
            '<div class="action-plan">'
            f'<div class="ap-title">🎯 Action Plan — Reduce "{top_cat}" Spending</div>'
            f'<div class="ap-body">{tips_html}</div>'
            "</div>",
            unsafe_allow_html=True,
        )
    else:
        st.caption("Insights will appear once you add expenses.")

st.markdown("")

# ===================================================================
# Expense Ledger
# ===================================================================

st.markdown('<div class="main-section-label">🧾 Expense Ledger</div>', unsafe_allow_html=True)

if month_expenses:
    import pandas as pd

    df = pd.DataFrame(month_expenses)[["date", "category", "description", "amount"]]
    df.columns = ["Date", "Category", "Description", "Amount (₹)"]

    column_config = {
        "Date": st.column_config.DateColumn("Date", format="DD MMM YYYY", width="small"),
        "Category": st.column_config.TextColumn("Category", width="small"),
        "Description": st.column_config.TextColumn("Description", width="large"),
        "Amount (₹)": st.column_config.NumberColumn("Amount (₹)", format="₹%.2f", width="small"),
    }

    st.dataframe(
        df,
        column_config=column_config,
        use_container_width=True,
        hide_index=True,
        height=min(len(df) * 38 + 40, 420),
    )
else:
    st.info("No transactions for this period.")

st.markdown(
    '<div class="app-footer">Smart Expense Tracker v1.0 · Built with Streamlit</div>',
    unsafe_allow_html=True,
)
