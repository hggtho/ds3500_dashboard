import pandas as pd
import choropleth_map as cm
import chart as chart
import sankey as sk

class COVID:

    def load_data(self, filename):
        self.df = pd.read_csv(filename)
        self.df.fillna(0, inplace=True)
        return self.df

    def clean_data(self):
        self.df['first_seq'] = pd.to_datetime(self.df['first_seq'])
        self.df['last_seq'] = pd.to_datetime(self.df['last_seq'])
        self.df['censure_date'] = pd.to_datetime(self.df['censure_date'])

    def get_countries(self):
        return sorted(self.df["Country"].unique())


    def get_country_data(self, country):
        return self.df[self.df["Country"] == country][["Country", "total_cases", "total_deaths","mortality_rate","growth_rate"]]

    def generate_map(self, column):
        return cm.make_choropleth(self.df, column, title=f"{column.replace('_', ' ').title()} by Country")

    def generate_barchart(self, country):
        return chart.create_bar_chart(self.df, country)

    def extract_table(self, country):
        # filter columns
        table = self.df[['Country', 'variant', 'num_seqs']]

        # convert country to lower case and make new table to only chosen country
        table.country = table.Country.str.lower()
        if country == 'All':
            table_country = table
        else:
            table_country = table[table.Country == country]

        return table_country

def main():
    covid_data = COVID()
    covid_data.load_data("surv_variants.csv")
    covid_map_cases = covid_data.generate_map("total_cases")
    covid_map_cases.show()


if __name__ == "__main__":
    main()
