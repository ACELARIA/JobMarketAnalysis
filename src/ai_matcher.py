import json
import re

from src.ai_services import AIService


class ResumeMatcher:

    def __init__(self):
        self.ai = AIService()

    def _default_result(self):
        return {
            "match_score": 0,
            "strengths": [],
            "missing_skills": [],
            "rewritten_bullets": []
        }

    def match(self, resume, job_description):

        # Limit input size for faster inference
        resume = str(resume)[:1500]
        job_description = str(job_description)[:1500]

        prompt = f"""
You are an expert technical recruiter.

Compare the following resume with the job description.

Evaluate:
- Skills
- Experience
- Responsibilities
- Qualifications

Return ONLY valid JSON.

JSON Schema:

{{
    "match_score": 0,
    "strengths": [],
    "missing_skills": [],
    "rewritten_bullets": [
        "",
        "",
        ""
    ]
}}

Resume:

{resume}

Job Description:

{job_description}
"""

        print("\nGenerating AI response...\n")

        response = self.ai.ask(prompt)

        if not response.strip():
            print("AI returned an empty response.")
            return self._default_result()

        print("\n==============================")
        print("Raw AI Response")
        print("==============================\n")
        print(response)

        # Extract JSON from the response
        match = re.search(r"\{[\s\S]*\}", response)

        if not match:
            print("\nNo JSON object found in AI response.")
            return self._default_result()

        json_text = match.group()

        try:

            result = json.loads(json_text)

        except json.JSONDecodeError as e:

            print("\nJSON Parsing Error")
            print(e)

            return self._default_result()

        # Ensure required keys exist
        result.setdefault("match_score", 0)
        result.setdefault("strengths", [])
        result.setdefault("missing_skills", [])
        result.setdefault("rewritten_bullets", [])

        # Ensure correct data types
        if not isinstance(result["strengths"], list):
            result["strengths"] = []

        if not isinstance(result["missing_skills"], list):
            result["missing_skills"] = []

        if not isinstance(result["rewritten_bullets"], list):
            result["rewritten_bullets"] = []

        # Convert score to percentage
        score = result["match_score"]

        try:

            if isinstance(score, str):
                score = score.replace("%", "").strip()
                score = float(score)

            elif isinstance(score, int):
                score = float(score)

            elif isinstance(score, float):
                pass

            else:
                score = 0

            if score <= 1:
                score *= 100

            score = max(0, min(100, round(score)))

            result["match_score"] = score

        except Exception:

            result["match_score"] = 0

        return result