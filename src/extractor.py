from collections import Counter
import re


class SkillExtractor:

    def __init__(self):

        # 50+ technical skills
        self.skill_vocabulary = {
            "python",
            "java",
            "c",
            "c++",
            "c#",
            "sql",
            "mysql",
            "postgresql",
            "oracle",
            "mongodb",
            "redis",
            "firebase",
            "aws",
            "azure",
            "gcp",
            "docker",
            "kubernetes",
            "linux",
            "git",
            "github",
            "html",
            "css",
            "javascript",
            "typescript",
            "react",
            "angular",
            "vue",
            "node.js",
            "django",
            "flask",
            "fastapi",
            "spring",
            "tensorflow",
            "pytorch",
            "scikit-learn",
            "numpy",
            "pandas",
            "matplotlib",
            "tableau",
            "power bi",
            "excel",
            "machine learning",
            "deep learning",
            "artificial intelligence",
            "data analysis",
            "data visualization",
            "nlp",
            "computer vision",
            "opencv",
            "rest api",
            "graphql"
        }

    def extract(self, df):

        counter = Counter()

        for _, row in df.iterrows():

            text = (
                str(row["job_description"]) + " " +
                str(row["skills"])
            ).lower()

            for skill in self.skill_vocabulary:

                # Skills containing special characters
                if skill in [
                    "c++",
                    "c#",
                    "node.js",
                    "rest api",
                    "power bi"
                ]:

                    if skill in text:
                        counter[skill] += 1

                else:

                    pattern = r"\b" + re.escape(skill) + r"\b"

                    if re.search(pattern, text):
                        counter[skill] += 1

        return counter