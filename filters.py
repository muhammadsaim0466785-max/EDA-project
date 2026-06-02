import pandas as pd

def apply_filters(df, year_range=None, country=None, search_text=None, selected_countries=None):
    filtered = df.copy()
    if year_range:
        filtered = filtered[filtered['Year'].between(year_range[0], year_range[1])]
    if country and country != "All":
        filtered = filtered[filtered['Country Name'] == country]
    if selected_countries:
        filtered = filtered[filtered['Country Name'].isin(selected_countries)]
    if search_text:
        filtered = filtered[filtered.apply(lambda row: row.astype(str).str.contains(search_text, case=False).any(), axis=1)]
    return filtered