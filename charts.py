"""One function per chart. Each returns a Matplotlib figure."""
import matplotlib.pyplot as plt
import seaborn as sns

COLOR, PALETTE = "#2a6f97", "crest"
sns.set_theme(style="whitegrid", font_scale=1.05)

def label(col):
    return col.replace("_", " ").title()

def _fig(title, x="", y=""):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.set(title=title, xlabel=x, ylabel=y)
    return fig, ax

def _top(df, col, n=8):
    return df[df[col].isin(df[col].value_counts().head(n).index)]

def pie(df, cat):
    counts = df[cat].value_counts()
    top = counts.head(6).copy()
    if len(counts) > 6:
        top["Other"] = counts.iloc[6:].sum()
    fig, ax = _fig(f"Share of records by {label(cat)}")
    ax.pie(top, autopct="%1.0f%%", colors=sns.color_palette(PALETTE, len(top)),
           textprops={"color": "white"})
    ax.legend(top.index, loc="center left", bbox_to_anchor=(1, .5))
    return fig

def histogram(df, num):
    fig, ax = _fig(f"Distribution of {label(num)}", label(num), "Count")
    sns.histplot(df[num].dropna(), bins=30, color=COLOR, ax=ax)
    return fig

def line(df, date, num):
    fig, ax = _fig(f"Average {label(num)} by year", "Year", label(num))
    df.groupby(df[date].dt.year)[num].mean().plot(ax=ax, color=COLOR)
    ax.set_xlabel("Year")
    return fig

def bar(df, cat, num):
    data = df.groupby(cat)[num].mean().dropna().nlargest(10)
    fig, ax = _fig(f"Top {label(cat)} by average {label(num)}", f"Average {label(num)}", label(cat))
    ax.barh(data.index.astype(str), data.values, color=COLOR)
    ax.invert_yaxis()
    return fig

def scatter(df, x, y):
    from matplotlib.ticker import EngFormatter
    fig, ax = _fig(f"{label(y)} against {label(x)}", label(x), label(y))
    sns.scatterplot(data=df, x=x, y=y, s=15, alpha=.4, color=COLOR, ax=ax)
    ax.xaxis.set_major_formatter(EngFormatter())
    ax.yaxis.set_major_formatter(EngFormatter())
    return fig

def box(df, cat, num):
    fig, ax = _fig(f"{label(num)} spread by {label(cat)}")
    sns.boxplot(data=_top(df, cat), x=num, y=cat, color=COLOR, ax=ax)
    ax.set(xlabel=label(num), ylabel=label(cat))
    return fig

def heatmap(df, nums):
    fig, ax = _fig("Correlation between numerical columns", "Column", "Column")
    sns.heatmap(df[nums].corr(), annot=True, fmt=".2f", cmap="vlag", vmin=-1, vmax=1,
                annot_kws={"size": 8}, ax=ax)
    return fig

def area(df, date):
    totals = df.groupby(df[date].dt.year).size().cumsum()
    fig, ax = _fig("Cumulative records over time", "Year", "Total records")
    ax.fill_between(totals.index, totals.values, color=COLOR, alpha=.6)
    return fig

def count(df, cat):
    data = _top(df, cat, 12)
    fig, ax = _fig(f"Number of records per {label(cat)}")
    sns.countplot(data=data, y=cat, order=data[cat].value_counts().index, color=COLOR, ax=ax)
    ax.set(xlabel="Count", ylabel=label(cat))
    return fig

def violin(df, cat, num):
    fig, ax = _fig(f"{label(num)} density by {label(cat)}")
    sns.violinplot(data=_top(df, cat, 6), x=num, y=cat, color=COLOR, cut=0, ax=ax)
    ax.set(xlabel=label(num), ylabel=label(cat))
    return fig
