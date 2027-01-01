from fastapi import FastAPI, Form
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app = FastAPI(
    title="orbit-lab-144",
    description="Sixteen Claude Code skills that make animations for reels",
    version="0.1.0",
)

possible_static = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static")
if os.path.isdir(possible_static):
    app.mount("/static", StaticFiles(directory=possible_static), name="static")
elif os.path.isdir(os.path.join(os.getcwd(), "static")):
    app.mount("/static", StaticFiles(directory=os.getcwd()), name="static")

@app.get("/")
async def root():
    candidates = [
        os.path.join(os.path.dirname(os.path.dirname(__file__)), "static", "index.html"),
        os.path.join(os.getcwd(), "static", "index.html"),
        "static/index.html",
    ]
    for path in candidates:
        if os.path.exists(path):
            return FileResponse(path)
    return {"message": "orbit-lab-144 API", "status": "running"}

@app.post("/skills")
async def list_skills(skill: str = Form(...)):
    skills = [
        "PS2", "Sims", "Roblox", "Anthropic", "Vox",
        "low-poly", "Minecraft", "Kurzgesagt",
    ]
    normalized = skill.lower().replace(" ", "")
    available_normalized = [s.lower().replace(" ", "") for s in skills]
    if normalized in available_normalized:
        return {"skill": skill, "message": f"Generating animation with {skill} skill..."}
    return {"skill": skill, "message": f"Skill '{skill}' not in available list. Available: {', '.join(skills)}"}
