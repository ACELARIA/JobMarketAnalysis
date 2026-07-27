import pandas as pd


class DataCleaner:

    def clean(self, df):

        print("\nCleaning Dataset...")

        print(f"Rows before cleaning : {len(df)}")

        # Remove duplicates
        df = df.drop_duplicates()

        # Fill missing text values
        text_columns = [
            "job_title",
            "role",
            "job_description",
            "skills",
            "experience",
            "qualifications",
            "salary_range",
            "location",
            "work_type"
        ]

        for column in text_columns:

            if column in df.columns:

                df[column] = (
                    df[column]
                    .fillna("Unknown")
                )

        # Standardize job titles to lowercase
        if "job_title" in df.columns:
            df["job_title"] = df["job_title"].str.lower()

        print(f"Rows after cleaning : {len(df)}")

        # Reset the index
        df = df.reset_index(drop=True)

        return df