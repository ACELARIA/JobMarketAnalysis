from pathlib import Path
import pandas as pd


class JobLoader:
    """
    Loads the job dataset from CSV.
    """

    def __init__(self, filepath: str):
        self.filepath = Path(filepath)

    def load(self):

        try:

            if not self.filepath.exists():
                print("\nERROR: Dataset file not found.")
                print(f"Expected location: {self.filepath}")
                return pd.DataFrame()

            df = pd.read_csv(self.filepath)

            if df.empty:
                print("\nERROR: Dataset is empty.")
                return pd.DataFrame()

            # Standardize column names
            df.columns = (
                df.columns
                .str.strip()
                .str.lower()
                .str.replace(" ", "_")
            )

            # Remove index columns if present
            df = df.loc[:, ~df.columns.str.contains("^unnamed")]

            return df

        except pd.errors.EmptyDataError:
            print("\nERROR: CSV file contains no data.")
            return pd.DataFrame()

        except Exception as e:
            print("\nERROR while loading dataset:")
            print(e)
            return pd.DataFrame()