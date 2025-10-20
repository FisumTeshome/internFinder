from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import models, schemas, database, matching

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="InternFinder - Backend")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/users", response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    skills_clean = [s.strip() for s in user.skills if s.strip()]
    db_user = models.User(name=user.name, skills=",".join(skills_clean))
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return {"id": db_user.id, "name": db_user.name, "skills": db_user.skills.split(",") if db_user.skills else []}


@app.post("/internships", response_model=schemas.InternshipOut)
def create_internship(intern: schemas.InternshipCreate, db: Session = Depends(get_db)):
    tags_clean = [t.strip() for t in intern.tags if t.strip()]
    db_int = models.Internship(title=intern.title, description=intern.description, tags=",".join(tags_clean))
    db.add(db_int)
    db.commit()
    db.refresh(db_int)
    return {"id": db_int.id, "title": db_int.title, "description": db_int.description, "tags": db_int.tags.split(",") if db_int.tags else []}


@app.get("/recommendations/{user_id}")
def recommendations(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    internships = db.query(models.Internship).all()
    internships_list = []
    for it in internships:
        internships_list.append({
            "id": it.id,
            "title": it.title,
            "description": it.description,
            "tags": it.tags.split(",") if it.tags else []
        })
    recs = matching.recommend_top_k(user.skills.split(",") if user.skills else [], internships_list, k=3)
    out = []
    for r in recs:
        it = r["internship"]
        out.append({"id": it["id"], "title": it["title"], "description": it["description"], "tags": it["tags"], "score": r["score"]})
    return {"recommendations": out}


@app.get("/seed")
def seed(db: Session = Depends(get_db)):
    """Add a few sample internships for demo"""
    samples = [
        {"title": "Backend Engineering Intern", "description": "Work on REST APIs with Python and FastAPI. Experience with SQL and ORM.", "tags": ["python", "fastapi", "sql"]},
        {"title": "Machine Learning Intern", "description": "Build and evaluate ML models using scikit-learn and PyTorch. Data preprocessing and feature engineering.", "tags": ["ml", "scikit-learn", "python"]},
        {"title": "Frontend Intern", "description": "Develop React.js UI components, work with REST APIs and modern JS toolchain.", "tags": ["react", "javascript", "css"]},
        {"title": "Data Engineering Intern", "description": "ETL pipelines, SQL, and data warehouses. Experience with Python and big data tools a plus.", "tags": ["sql", "etl", "python"]}
    ]
    created = []
    for s in samples:
        db_int = models.Internship(title=s["title"], description=s["description"], tags=",".join(s["tags"]))
        db.add(db_int)
        db.commit()
        db.refresh(db_int)
        created.append({"id": db_int.id, "title": db_int.title})
    return {"seeded": created}
