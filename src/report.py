import os
from datetime import datetime


class ReportGenerator:

    def __init__(self):

        self.output_dir = "output"

        os.makedirs(self.output_dir, exist_ok=True)

    def generate(
        self,
        df,
        skill_counts,
        job_title,
        ai_result
    ):

        report_path = os.path.join(
            self.output_dir,
            "report.md"
        )

        with open(report_path, "w", encoding="utf-8") as report:

            # ----------------------------------------------------

            report.write("# Job Market Skill Analyzer & AI Resume Matcher\n\n")

            report.write("---\n\n")

            report.write("## Project Overview\n\n")

            report.write(
                "This project analyzes a dataset of real-world job postings to identify "
                "the most in-demand technical skills, visualize hiring trends, and "
                "evaluate how well a candidate's resume matches a selected job posting "
                "using a locally hosted Large Language Model (Qwen3.5 running through Ollama).\n\n"
            )

            report.write("---\n\n")

            # ----------------------------------------------------

            report.write("# Dataset Summary\n\n")

            report.write("| Metric | Value |\n")
            report.write("|--------|------:|\n")
            report.write(f"| Total Job Postings | {len(df)} |\n")
            report.write(f"| Total Features | {len(df.columns)} |\n")
            report.write(f"| Missing Values | {df.isnull().sum().sum()} |\n")
            report.write(f"| Duplicate Records | {df.duplicated().sum()} |\n")

            report.write("\n---\n\n")

            # ----------------------------------------------------

            report.write("# Top 15 Most In-Demand Skills\n\n")

            report.write("| Rank | Skill | Frequency |\n")
            report.write("|----:|-------|----------:|\n")

            for rank, (skill, count) in enumerate(skill_counts.most_common(15), start=1):

                report.write(
                    f"| {rank} | {skill.title()} | {count} |\n"
                )

            report.write("\n---\n\n")

            # ----------------------------------------------------

            report.write("# AI Resume Evaluation\n\n")

            report.write(f"## Selected Job\n\n")
            report.write(f"**{job_title}**\n\n")

            report.write("## Resume Match Score\n\n")

            report.write(
                f"# **{ai_result['match_score']} / 100**\n\n"
            )

            report.write("---\n\n")

            # ----------------------------------------------------

            report.write("## Candidate Strengths\n\n")

            if ai_result["strengths"]:

                for item in ai_result["strengths"]:
                    report.write(f"- {item}\n")

            else:

                report.write("- None\n")

            report.write("\n")

            # ----------------------------------------------------

            report.write("## Missing Skills\n\n")

            if ai_result["missing_skills"]:

                for item in ai_result["missing_skills"]:
                    report.write(f"- {item}\n")

            else:

                report.write("- None\n")

            report.write("\n")

            # ----------------------------------------------------

            report.write("## Suggested Resume Improvements\n\n")

            if ai_result["rewritten_bullets"]:

                for item in ai_result["rewritten_bullets"]:
                    report.write(f"- {item}\n")

            else:

                report.write("- None\n")

            report.write("\n---\n\n")

            # ----------------------------------------------------

            report.write("# Generated Visualizations\n\n")

            report.write("| Chart | Location |\n")
            report.write("|------|----------|\n")
            report.write("| Top Skills | output/top_skills.png |\n")
            report.write("| Location Distribution | output/location_chart.png |\n")
            report.write("| Experience Distribution | output/experience_chart.png |\n")
            report.write("| Salary Distribution | output/salary_chart.png |\n")


            report.write("\n---\n\n")

            # ----------------------------------------------------

            report.write("# Technologies Used\n\n")

            technologies = [

                "Python",

                "Pandas",

                "NumPy",

                "Matplotlib",

                "Requests",

                "JSON",

                "Ollama",

                "Qwen3.5 4B",

                "VS Code",

                "Git",

                "GitHub"

            ]

            for tech in technologies:

                report.write(f"- {tech}\n")

            report.write("\n---\n\n")

            # ----------------------------------------------------

            report.write("# Project Features\n\n")

            features = [

                "Load job postings from CSV",

                "Automatic data cleaning",

                "Object-Oriented Programming using JobPosting class",

                "Skill extraction using custom vocabulary",

                "Skill frequency analysis",

                "Location analysis",

                "Experience distribution analysis",

                "Automatic chart generation",

                "Resume matching using Local Qwen AI",

                "AI-generated resume improvements",

                "Automatic Markdown report generation"

            ]

            for feature in features:

                report.write(f"- ✅ {feature}\n")

            report.write("\n---\n\n")

            # ----------------------------------------------------

            report.write("# Project Statistics\n\n")

            report.write(f"- Dataset Size : **{len(df)} jobs**\n")
            report.write(f"- Skills Identified : **{len(skill_counts)}**\n")
            report.write(f"- Match Score : **{ai_result['match_score']}%**\n")
            report.write(f"- Report Generated : **{datetime.now().strftime('%d-%m-%Y %H:%M:%S')}**\n")

            report.write("\n---\n\n")

            # ----------------------------------------------------

            report.write(
                "_This report was automatically generated by the "
                "**Job Market Skill Analyzer & AI Resume Matcher**._\n"
            )

        print("\nReport generated successfully!")
        print(f"Saved to: {report_path}")