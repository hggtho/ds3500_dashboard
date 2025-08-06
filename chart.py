"""
File to create scatterplot for the relationship between mortality rate and growth rate
"""
# Install the module
import pandas as pd
import altair as alt

def create_bar_chart(df, country="All"):
    """Generates a bar chart showing the relationship between duration and variants."""

    # Filter data for the selected country
    df_filtered = df if country == "All" else df[df["Country"] == country].copy()

    # Group by variant and calculate the average duration
    df_grouped = df_filtered.groupby("variant", as_index=False)["duration"].sum()

    # Create the bar chart
    bar_chart = alt.Chart(df_grouped).mark_bar().encode(
        x=alt.X("variant:N", title="Variant"),  # Sorting by duration
        y=alt.Y("duration:Q", title="Average Epidemic Duration (Days)"),
        color=alt.Color("variant:N", legend=alt.Legend(title="Variant Type")),
        tooltip=["variant", alt.Tooltip("duration:Q", title="Avg. Duration (Days)")]
    ).properties(
        width=700,
        height=500,
        title="Average Epidemic Duration by Variant Type"
    ).configure_view(
        strokeWidth=0  # Remove borders for a seamless look
    ).configure(
        background="#1E1E1E"  # Dark background
    ).configure_axis(
        gridColor="#555555",  # Dim grid color
        domainColor="#AAAAAA",
        labelColor="#FFFFFF",
        titleColor="#FFFFFF"
    ).configure_legend(
        labelColor="#FFFFFF",
        titleColor="#FFFFFF"
    ).configure_title(
        color="#FFFFFF"
    )

    return bar_chart
