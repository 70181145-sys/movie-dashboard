import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import streamlit as st
import charts
from filters import apply_filters, column_types, load_data

st.set_page_config(page_title="Movie Dashboard", layout="wide")
data = st.cache_data(load_data)()
dates, nums, cats = column_types(data)
st.title("Movie Dashboard")
st.write("Explore how movie output, money and ratings vary by year and genre. Use the sidebar to filter.")
if not nums or not cats:
    st.error("The dataset needs at least one numerical and one categorical column.")
    st.stop()

def pick(options, preferred):
    return options.index(preferred) if preferred in options else 0

# Sidebar filters. Changing "run" gives widgets new keys, which resets them.
run = st.session_state.setdefault("run", 0)
with st.sidebar:
    st.header("Filters")
    if st.button("Reset filters"):
        st.session_state.run += 1
        st.rerun()
    date_col = dates[0] if dates else None
    chosen_dates, ranges, choices = None, {}, {}
    if date_col:
        low, high = data[date_col].min().date(), data[date_col].max().date()
        picked = st.date_input("Date range", (low, high), low, high, key=f"d{run}")
        if len(picked) == 2 and tuple(picked) != (low, high):
            chosen_dates = picked
    cat = st.selectbox("Category column", cats, pick(cats, "main_genre"), key=f"c{run}")
    choices[cat] = st.multiselect("Categories", sorted(data[cat].dropna().astype(str).unique()), key=f"v{run}{cat}")
    other = [c for c in cats if c != cat]
    if other:
        col = st.selectbox("Multi-select column", other, pick(other, "original_language"), key=f"m{run}{cat}")
        choices[col] = st.multiselect("Values", sorted(data[col].dropna().astype(str).unique()), key=f"w{run}{col}")
    num = st.selectbox("Numerical column", nums, pick(nums, "vote_average"), key=f"n{run}")
    low, high = float(data[num].min()), float(data[num].max())
    if low < high:
        span = st.slider("Range", low, high, (low, high), key=f"s{run}{num}")
        if span != (low, high):
            ranges[num] = span
    texts = [c for c in data.columns if c not in nums + dates]
    text_col = st.selectbox("Search in", texts, pick(texts, "title"), key=f"t{run}")
    text = st.text_input("Keyword", key=f"q{run}")

df = apply_filters(data, date_col, chosen_dates, ranges, choices, text_col, text)
if df.empty:
    st.warning("No records match. Loosen a filter or press Reset filters.")
    st.stop()

# KPI cards
def short(x):
    for size, unit in [(1e9, "B"), (1e6, "M"), (1e3, "K")]:
        if abs(x) >= size:
            return f"{x / size:.1f}{unit}"
    return f"{x:.1f}"

kpis = [("Records", f"{len(df):,}")]
for word, func in [("Average", "mean"), ("Highest", "max"), ("Lowest", "min")]:
    value = getattr(df[num], func)()
    kpis.append((f"{word} {charts.label(num)}", short(value)))
for slot, (name, value) in zip(st.columns(4), kpis):
    slot.metric(name, value)

x = st.selectbox("Scatter: horizontal axis", nums, pick(nums, "budget"))
y = st.selectbox("Scatter: vertical axis", nums, pick(nums, "revenue"))

def show(figures):
    for i in range(0, len(figures), 2):
        for slot, fig in zip(st.columns(2), figures[i:i + 2]):
            slot.pyplot(fig)
            plt.close(fig)

st.header("Categories")
show([charts.pie(df, cat), charts.count(df, cat), charts.bar(df, cat, num)])
st.header("Distributions")
show([charts.histogram(df, num), charts.box(df, cat, num), charts.violin(df, cat, num)])
st.header("Relationships")
show([charts.scatter(df, x, y), charts.heatmap(df, nums)])
if date_col and df[date_col].notna().any():
    st.header("Trends over time")
    show([charts.line(df, date_col, num), charts.area(df, date_col)])
