import matplotlib.pyplot as plt
import seaborn as sns

PALETTE = "Blues_d"

def pie_chart(df, col):
    fig, ax = plt.subplots()
    counts = df[col].value_counts().head(8)
    ax.pie(counts, labels=counts.index, autopct='%1.1f%%', startangle=140)
    ax.set_title(f"Distribution by {col}")
    return fig

def histogram(df, col):
    fig, ax = plt.subplots()
    sns.histplot(df[col].dropna(), kde=True, ax=ax, color='steelblue')
    ax.set_title(f"Histogram of {col}")
    ax.set_xlabel(col)
    return fig

def line_chart(df, x, y):
    fig, ax = plt.subplots()
    data = df.groupby(x)[y].mean().reset_index()
    ax.plot(data[x], data[y], marker='o', color='steelblue')
    ax.set_title(f"{y} over {x}")
    ax.set_xlabel(x); ax.set_ylabel(y)
    return fig

def bar_chart(df, col, val):
    fig, ax = plt.subplots()
    data = df.groupby(col)[val].mean().nlargest(10)
    sns.barplot(x=data.values, y=data.index, ax=ax, palette=PALETTE)
    ax.set_title(f"Top 10 by {val}")
    return fig

def scatter_plot(df, x, y):
    fig, ax = plt.subplots()
    ax.scatter(df[x], df[y], alpha=0.5, color='steelblue')
    ax.set_xlabel(x); ax.set_ylabel(y)
    ax.set_title(f"{x} vs {y}")
    return fig

def box_plot(df, col):
    fig, ax = plt.subplots()
    sns.boxplot(y=df[col].dropna(), ax=ax, color='steelblue')
    ax.set_title(f"Box Plot: {col}")
    return fig

def heatmap(df):
    fig, ax = plt.subplots(figsize=(10, 6))
    numeric = df.select_dtypes(include='number')
    sns.heatmap(numeric.corr(), annot=True, fmt=".2f", cmap='Blues', ax=ax)
    ax.set_title("Correlation Heatmap")
    return fig

def area_chart(df, x, y):
    fig, ax = plt.subplots()
    data = df.groupby(x)[y].sum().reset_index()
    ax.fill_between(data[x], data[y], alpha=0.4, color='steelblue')
    ax.plot(data[x], data[y], color='steelblue')
    ax.set_title(f"Area Chart: {y} over {x}")
    return fig

def count_plot(df, col):
    fig, ax = plt.subplots()
    order = df[col].value_counts().head(10).index
    sns.countplot(y=df[col], order=order, ax=ax, palette=PALETTE)
    ax.set_title(f"Count of {col}")
    return fig

def violin_plot(df, x, y):
    fig, ax = plt.subplots()
    top = df[x].value_counts().head(6).index
    sns.violinplot(data=df[df[x].isin(top)], x=x, y=y, ax=ax, palette=PALETTE)
    ax.set_title(f"Violin Plot: {y} by {x}")
    plt.xticks(rotation=30)
    return fig