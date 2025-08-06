import panel as pn
from covid_data import COVID
import sankey as sk

# Loads javascript dependencies and configures Panel (required)
pn.extension()


# Load dataset to extract country names
covid_data = COVID()
covid_data.load_data("surv_variants.csv")
country_list = covid_data.get_countries()

# WIDGET DECLARATIONS


# Search Widgets
column_selector = pn.widgets.Select(name="Select Data Column", options=["total_cases", "total_deaths", "mortality_rate", "growth_rate"])
country_selector = pn.widgets.Select(name="Select Country", options=["All"] + country_list)

# Plotting widgets
width = pn.widgets.IntSlider(name="Width", start=250, end=2000, step=250, value=1000)
height = pn.widgets.IntSlider(name="Height", start=200, end=2500, step=100, value=1000)


# CALLBACK FUNCTIONS
def update_map(selected_column):
    return covid_data.generate_map(selected_column)

def bar(selected_country):
    return covid_data.generate_barchart(selected_country)

def sankey(country, width, height):
    local = covid_data.extract_table(country)
    return sk.make_sankey(local, "Country", "variant", vals="num_seqs", width=width, height=height)

# CALLBACK BINDINGS (Connecting widgets to callback functions)
map_display = pn.bind(update_map, column_selector)
sankey_display = pn.bind(sankey, country_selector, width, height)
bar_chart = pn.bind(bar, country_selector)

# DASHBOARD WIDGET CONTAINERS ("CARDS")
card_width = 320


search_card = pn.Card(
    pn.Column(
        column_selector
    ),
    title="Search", width=card_width, collapsed=False
)

country_card = pn.Card(
    pn.Column(
        country_selector
    ),
    title="Choose a country",width=card_width, collapsed=False
)

plot_card = pn.Card(
    pn.Column(
        width,
        height
    ),

    title="Plot", width=card_width, collapsed=True
)


# LAYOUT
layout = pn.template.FastListTemplate(
    title="COVID Data Dashboard",
    sidebar=[
        search_card,
        country_card,
        plot_card
    ],
    main=[
        pn.Tabs(
            ("Choropleth Map", map_display),
            ("Sankey Diagram", sankey_display),
            ("Bar chart", bar_chart),
            active=0  # Default active tab
        )
    ],
    theme="dark",
    theme_toggle=True,
    header_background="#fc7979",

).servable()

layout.show()