from src.loader import JobLoader
from src.cleaner import DataCleaner
from src.models import JobPosting
from src.extractor import SkillExtractor
from src.analysis import DataAnalyzer
from src.visualization import Visualizer
from src.ai_matcher import ResumeMatcher
from src.report import ReportGenerator


# -------------------------------------------------
# Load and clean dataset
# -------------------------------------------------

def load_and_clean_data():

    try:

        loader = JobLoader("data/raw/jobs.csv")

        df = loader.load()

        cleaner = DataCleaner()

        df = cleaner.clean(df)

        return df

    except Exception as e:

        print("\nDataset Error:", e)

        exit()


# -------------------------------------------------
# Display dataset summary
# -------------------------------------------------

def display_dataset_info(df):

    print("\n==============================")
    print("DATASET SUMMARY")
    print("==============================")

    print(f"\nTotal Jobs      : {len(df)}")
    print(f"Total Columns   : {len(df.columns)}")

    print("\nColumns")

    for column in df.columns:
        print("-", column)

    print("\nMissing Values")

    print(df.isnull().sum())


# -------------------------------------------------
# Demonstrate JobPosting class
# -------------------------------------------------

def test_job_posting(df):

    first_job = JobPosting(
        experience=df.loc[0, "experience"],
        qualifications=df.loc[0, "qualifications"],
        salary_range=df.loc[0, "salary_range"],
        location=df.loc[0, "location"],
        work_type=df.loc[0, "work_type"],
        company_size=df.loc[0, "company_size"],
        preference=df.loc[0, "preference"],
        job_title=df.loc[0, "job_title"],
        role=df.loc[0, "role"],
        job_description=df.loc[0, "job_description"],
        benefits=df.loc[0, "benefits"],
        skills=df.loc[0, "skills"],
        responsibilities=df.loc[0, "responsibilities"],
        company=df.loc[0, "company"]
    )

    print("\n==============================")
    print("JOB POSTING DEMO")
    print("==============================")

    print("\nJob Summary")
    print(first_job.summary())

    print("\nSkill List")
    print(first_job.get_skill_list())


# -------------------------------------------------
# Skill Analysis
# -------------------------------------------------

def analyze_skills(df):

    extractor = SkillExtractor()

    skill_counts = extractor.extract(df)

    print("\n==============================")
    print("TOP 15 IN-DEMAND SKILLS")
    print("==============================\n")

    for skill, count in skill_counts.most_common(15):
        print(f"{skill:<25} {count}")

    analyzer = DataAnalyzer(df)

    locations = analyzer.top_locations()

    experience = analyzer.experience_distribution()
    salary = analyzer.salary_distribution()

    visualizer = Visualizer()

    visualizer.skill_chart(skill_counts)
    visualizer.location_chart(locations)
    visualizer.experience_chart(experience)
    visualizer.salary_chart(salary)

    print("\nCharts generated successfully!")

    return skill_counts


# -------------------------------------------------
# Resume Matching
# -------------------------------------------------

def run_ai_match(df):

    print("\n==============================")
    print("AI RESUME MATCHING")
    print("==============================")

    try:

        with open(
            "data/resumes/sample_resume.txt",
            "r",
            encoding="utf-8"
        ) as file:

            resume = file.read().strip()

    except FileNotFoundError:

        print("\nERROR: Resume file not found.")
        return None, None

    except Exception as e:

        print("\nResume Error:", e)
        return None, None

    if not resume:

        print("\nERROR: Resume file is empty.")
        return None, None

    print("\nResume loaded successfully.")

    print("\nAvailable Jobs\n")

    limit = min(10, len(df))

    for i in range(limit):

        print(f"{i}. {df.loc[i, 'job_title']}")

    while True:

        try:

            choice = int(input("\nChoose a job number (0-9): "))

            if 0 <= choice < limit:
                break

            print("Invalid job number.")

        except ValueError:

            print("Please enter a valid number.")

    selected_job = df.loc[choice]

    print("\nSelected Job")
    print(selected_job["job_title"])

    job_description = f"""
Job Title:
{selected_job['job_title']}

Role:
{selected_job['role']}

Required Skills:
{selected_job['skills']}

Responsibilities:
{selected_job['responsibilities']}

Qualifications:
{selected_job['qualifications']}

Experience:
{selected_job['experience']}
"""

    matcher = ResumeMatcher()

    try:

        print("\nSending request to local Qwen...")

        result = matcher.match(
            resume,
            job_description
        )

    except Exception as e:

        print("\nAI Error:", e)

        return None, None

    print("\n==============================")
    print("AI MATCH RESULT")
    print("==============================")

    print(f"\nOverall Match Score : {result['match_score']}%")

    print("\nCandidate Strengths")

    if result["strengths"]:

        for item in result["strengths"]:
            print(f"✓ {item}")

    else:

        print("None")

    print("\nMissing Skills")

    if result["missing_skills"]:

        for item in result["missing_skills"]:
            print(f"• {item}")

    else:

        print("None")

    print("\nSuggested Resume Bullet Points")

    if result["rewritten_bullets"]:

        for item in result["rewritten_bullets"]:
            print(f"• {item}")

    else:

        print("None")

    return result, selected_job["job_title"]


# -------------------------------------------------
# Main
# -------------------------------------------------

def main():

    print("\n============================================")
    print(" JOB MARKET SKILL ANALYZER & AI RESUME MATCHER ")
    print("============================================")

    # Load dataset
    df = load_and_clean_data()

    # Stop if loading failed
    if df is None or df.empty:
        print("\nERROR: No dataset available.")
        return

    # Dataset summary
    display_dataset_info(df)

    # Demonstrate JobPosting class
    test_job_posting(df)

    # Skill analysis + charts
    skill_counts = analyze_skills(df)

    # AI Resume Matching
    ai_result, job_title = run_ai_match(df)

    # Stop if AI matching failed
    if ai_result is None:
        print("\nReport was not generated.")
        return

    # Generate report
    report = ReportGenerator()

    report.generate(
        df=df,
        skill_counts=skill_counts,
        job_title=job_title,
        ai_result=ai_result
    )

    print("\n============================================")
    print("PROJECT COMPLETED SUCCESSFULLY")
    print("============================================")

    print("\nGenerated Files")
    print("✓ output/report.md")
    print("✓ output/top_skills.png")
    print("✓ output/location_chart.png")
    print("✓ output/experience_chart.png")
    print("✓ output/charts/salary_distribution.png")

    print("\nThank you for using Job Market Skill Analyzer!")


if __name__ == "__main__":
    main()