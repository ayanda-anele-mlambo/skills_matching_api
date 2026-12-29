from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

def get_score(user_skills, job_skills):
    user_set = set([s.lower().strip() for s in user_skills])
    job_set = set([s.lower().strip() for s in job_skills])
    if not user_set or not job_set:
        return 0
    overlap = user_set & job_set
    return len(overlap) / len(job_set)

class SkillsRequest(BaseModel):
    user_skills: List[str]
    job_skills: List[str]

@app.post("/match")
def match_skills(request: SkillsRequest):
    score = get_score(request.user_skills, request.job_skills)
    return {"similarity_score": score}
