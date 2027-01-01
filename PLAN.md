# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

animation-generation

## Roadmap

### setup — Project scaffolding

Status: done

Acceptance:
- Python project structure with FastAPI
- Project can be installed with pip
- Basic project layout established

Implementation: `src/orbit_lab_144/__init__.py`, `src/orbit_lab_144/app.py`, `pyproject.toml`

### skill-selector — Skill selection UI

Status: done

Acceptance:
- User can type a skill name and see available skills
- Skill list displays sixteen Claude animation skills

Implementation: `static/index.html with skill list`, `CSS styling`, `FastAPI /skills endpoint`

### animation-generation — Animation generation

Status: in_progress

Acceptance:
- User inputs skill name and idea, generates animation
- Output produces animation data

Implementation: `FastAPI /skills endpoint with animation triggering`, `Integration with skill selection UI`

### windows-support — Windows Support

Status: planned

Acceptance:
- Package works on Windows platforms
- Installation works without Linux VM

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
