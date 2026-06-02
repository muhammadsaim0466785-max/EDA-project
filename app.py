import streamlit as st
import pandas as pd
import ssl
from charts import *
from filters import apply_filters

ssl._create_default_https_context = ssl._create_unverified_context

st.set_page_config(page_title="ACS Dashboard", layout="wide")
st.title("🇺🇸 US Census – American Community Survey Dashboard")
st.caption("Exploratory Data Analysis | Instructor: Ali Hassan Sherazi")

@st.cache_data
def load_data():
    url = "https://raw.githubusercontent.com/datasets/population/main/data/population.csv"
    return pd.read_csv(url)

df = load_data()
num_cols = df.select_dtypes(include='number').columns.tolist()
cat_cols = df.select_dtypes(include='object').columns.tolist()

# --- SIDEBAR FILTERS ---
st.sidebar.header("🔍 Filters")
search = st.sidebar.text_input("Search / Text Filter")
if 'Year' in df.columns:
    yr = st.sidebar.slider("Year Range", int(df['Year'].min()), int(df['Year'].max()), (int(df['Year'].min()), int(df['Year'].max())))
else:
    yr = None

cat_col = cat_cols[0] if cat_cols else None
selected_cat = st.sidebar.selectbox("Category Filter", ["All"] + (df[cat_col].dropna().unique().tolist() if cat_col else []))
multi = st.sidebar.multiselect("Multi-Select", df[cat_col].dropna().unique().tolist() if cat_col else [])
num_col = num_cols[0] if num_cols else None
if num_col:
    num_range = st.sidebar.slider(f"{num_col} Range", float(df[num_col].min()), float(df[num_col].max()), (float(df[num_col].min()), float(df[num_col].max())))

if st.sidebar.button("🔄 Reset Filters"):
    st.rerun()

# --- APPLY FILTERS ---
fdf = apply_filters(df, year_range=yr, country=selected_cat, search_text=search if search else None, selected_countries=multi if multi else None)
if num_col:
    fdf = fdf[fdf[num_col].between(num_range[0], num_range[1])]

# --- KPI CARDS ---
k1, k2, k3 = st.columns(3)
k1.metric("Total Records", f"{len(fdf):,}")
if num_col:
    k2.metric(f"Avg {num_col}", f"{fdf[num_col].mean():,.2f}")
    k3.metric(f"Max {num_col}", f"{fdf[num_col].max():,.2f}")

st.divider()

# --- CHARTS ---
c1, c2 = st.columns(2)
with c1:
    st.subheader("📊 Bar Chart")
    if cat_col and num_col:
        st.pyplot(bar_chart(fdf, cat_col, num_col))
with c2:
    st.subheader("🥧 Pie Chart")
    if cat_col:
        st.pyplot(pie_chart(fdf, cat_col))

c3, c4 = st.columns(2)
with c3:
    st.subheader("📈 Line Chart")
    if 'Year' in fdf.columns and num_col:
        st.pyplot(line_chart(fdf, 'Year', num_col))
with c4:
    st.subheader("📉 Histogram")
    if num_col:
        st.pyplot(histogram(fdf, num_col))

c5, c6 = st.columns(2)
with c5:
    st.subheader("🔵 Scatter Plot")
    if len(num_cols) >= 2:
        st.pyplot(scatter_plot(fdf, num_cols[0], num_cols[1]))
with c6:
    st.subheader("📦 Box Plot")
    if num_col:
        st.pyplot(box_plot(fdf, num_col))

st.subheader("🌡️ Heatmap")
st.pyplot(heatmap(fdf))

c7, c8 = st.columns(2)
with c7:
    st.subheader("🏔️ Area Chart")
    if 'Year' in fdf.columns and num_col:
        st.pyplot(area_chart(fdf, 'Year', num_col))
with c8:
    st.subheader("📋 Count Plot")
    if cat_col:
        st.pyplot(count_plot(fdf, cat_col))

st.subheader("🎻 Violin Plot")
if cat_col and num_col:
    st.pyplot(violin_plot(fdf, cat_col, num_col))