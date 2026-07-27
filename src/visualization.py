from pathlib import Path

import matplotlib.pyplot as plt


class Visualizer:

    def __init__(self):

        Path("output/charts").mkdir(
            parents=True,
            exist_ok=True
        )

    def skill_chart(self, skill_counts):

        skills = []
        counts = []

        for skill, count in skill_counts.most_common(15):
            skills.append(skill)
            counts.append(count)

        plt.figure(figsize=(10,6))

        plt.bar(skills, counts)

        plt.xticks(rotation=45)

        plt.title("Top 15 Skills")

        plt.tight_layout()

        plt.savefig(
            "output/charts/top_skills.png"
        )

        plt.close()

    def location_chart(self, locations):

        plt.figure(figsize=(10,6))

        locations.plot(kind="bar")

        plt.title("Jobs by Location")

        plt.tight_layout()

        plt.savefig(
            "output/charts/jobs_by_location.png"
        )

        plt.close()

    def experience_chart(self, experience):

        plt.figure(figsize=(10,6))

        experience.plot(kind="bar")

        plt.title("Experience Distribution")

        plt.tight_layout()

        plt.savefig(
            "output/charts/experience_distribution.png"
        )

        plt.close()

    def salary_chart(self, salary):

        
        if salary is None or len(salary) == 0:
            print("No salary data available")
            return

        plt.figure(figsize=(8,5))

        plt.hist(
            salary,
            bins=10
        )

        plt.title("Salary Distribution")
        plt.xlabel("Salary Range (K USD)")
        plt.ylabel("Number of Jobs")

        plt.tight_layout()

        plt.savefig(
            "output/charts/salary_distribution.png"
        )

        plt.close()

        print("Salary chart saved successfully")