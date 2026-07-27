class JobPosting:
    """
    Represents a single job posting.
    """

    def __init__(
        self,
        experience,
        qualifications,
        salary_range,
        location,
        work_type,
        company_size,
        preference,
        job_title,
        role,
        job_description,
        benefits,
        skills,
        responsibilities,
        company
    ):
        self.experience = experience
        self.qualifications = qualifications
        self.salary_range = salary_range
        self.location = location
        self.work_type = work_type
        self.company_size = company_size
        self.preference = preference
        self.job_title = job_title
        self.role = role
        self.job_description = job_description
        self.benefits = benefits
        self.skills = skills
        self.responsibilities = responsibilities
        self.company = company

    def summary(self):
        return (
            f"{self.job_title} | "
            f"{self.company} | "
            f"{self.location}"
        )

    def get_skill_list(self):
        if self.skills == "Unknown":
            return []

        return [
            skill.strip()
            for skill in self.skills.split(",")
        ]