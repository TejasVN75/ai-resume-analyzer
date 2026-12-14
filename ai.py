from openai import OpenAI
import json
import os

def analyze_resume(resume_text, user_goal):
    prompt = f"""
You are a senior software engineer and hiring manager.
Evaluate the resume based on the user's goal.

User goal: "{user_goal}"

STRICT RULES:
- Extract only relevant skills for this goal
- REMOVE irrelevant tools (e.g. excel for backend)
- Identify real gaps
- Generate roadmap only for missing skills
- Make output DIFFERENT based on goal

Return only JSON:
{{
"skills": [],
"missing_skills": [],
"roadmap": [],
"interview_questions": []
}}

Resume:
{resume_text}
"""
    try:
        client = OpenAI(
            api_key=os.environ["GEMINI_API_KEY"],
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        )
        response = client.chat.completions.create(
            model="gemini-flash-latest",
            temperature=0.3,
            reasoning_effort="low",
            messages=[
                {"role": "system", "content": "You're a strict hiring manager."},
                {"role": "user", "content": prompt},
            ],
        )
        content = response.choices[0].message.content.strip()
        start = content.find("{")
        end = content.rfind("}") + 1
        return json.loads(content[start:end])
    except Exception as e:
        return {"skills": [], "missing_skills": [], "roadmap": [],
                "interview_questions": [], "error": str(e)}