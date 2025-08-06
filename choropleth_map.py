import plotly.express as px
import pandas as pd

def make_choropleth(df, column,  **kwargs):
    title = kwargs.get('title', "Choropleth Map")
    color_scale = kwargs.get('color_scale', "Reds")

    fig = px.choropleth(
        df,
        locations="Country",
        locationmode="country names",
        color=column,
        hover_data={column: True},
        color_continuous_scale=color_scale,
        title=title
    )

    width = kwargs.get('width', 800)
    height = kwargs.get('height', 500)

    fig.update_layout(
        autosize=False,
        width=width,
        height=height,
        plot_bgcolor="#1E1E1E",
        paper_bgcolor="#1E1E1E",
        font=dict(color="white"),
    )

    return fig


def show_choropleth(df, column, **kwargs):
    fig = make_choropleth(df, column, **kwargs)
    fig.show()


