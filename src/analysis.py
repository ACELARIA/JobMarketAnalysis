import pandas as pd

class DataAnalyzer:

    def __init__(self, dataframe):
        self.df = dataframe

    def top_locations(self):

        return (
            self.df["location"]
            .value_counts()
            .head(10)
        )

    def work_type_distribution(self):

        return (
            self.df["work_type"]
            .value_counts()
        )

    def experience_distribution(self):

        return (
            self.df["experience"]
            .value_counts()
        )
    def salary_distribution(self):

        salary = (
            self.df["salary_range"]
            .astype(str)
            .str.extract(r'\$(\d+)K')[0]
        )

        salary = pd.to_numeric(
            salary,
            errors="coerce"
        )

        salary = salary.dropna()

        return salary