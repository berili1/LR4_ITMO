import logging
from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from .access import has_access
from .database import Base, engine, get_db
from .models import User, ProtectedResource
from .schemas import RegisterRequest
from .security import hash_password

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
log = logging.getLogger("lab4")
app = FastAPI(title="ЛР4 — мандатная модель доступа")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["*"], allow_headers=["*"])
DEMO = [
    ("Общедоступная инструкция", "public", "Материалы, доступные всем зарегистрированным пользователям."),
    ("Внутренний регламент", "internal", "Внутренние рабочие правила учебного проекта."),
    ("Конфиденциальный отчёт", "confidential", "Учебный пример конфиденциального документа."),
    ("Секретный архив", "secret", "Учебный пример ресурса с максимальным уровнем секретности."),
]
@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    with Session(engine) as db:
        if not db.scalar(select(ProtectedResource.id).limit(1)):
            db.add_all([ProtectedResource(name=n, classification=c, description=d) for n,c,d in DEMO])
            db.commit()
@app.get("/api/health")
def health(): return {"status": "ok"}
@app.post("/api/register", status_code=201)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    user = User(login=payload.login, password_hash=hash_password(payload.password), clearance="internal")
    db.add(user)
    try:
        db.commit(); db.refresh(user)
    except IntegrityError:
        db.rollback(); log.warning("registration_conflict login=%s", payload.login)
        raise HTTPException(status_code=409, detail="Этот логин уже занят")
    log.info("registration_success user_id=%s login=%s", user.id, user.login)
    return {"message":"Пользователь создан","user":{"id":user.id,"login":user.login,"clearance":user.clearance}}
@app.get("/api/resources")
def list_resources(login: str = Query(min_length=3, max_length=32), db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.login == login))
    if not user: raise HTTPException(status_code=404, detail="Пользователь не найден. Сначала зарегистрируйтесь.")
    items = db.scalars(select(ProtectedResource).order_by(ProtectedResource.id)).all()
    return {"user":{"login":user.login,"clearance":user.clearance},"resources":[{"id":r.id,"name":r.name,"classification":r.classification,"allowed":has_access(user.clearance,r.classification)} for r in items]}
@app.get("/api/resources/{resource_id}")
def read_resource(resource_id: int, login: str, db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.login == login))
    if not user: raise HTTPException(status_code=404, detail="Пользователь не найден")
    resource = db.get(ProtectedResource, resource_id)
    if not resource: raise HTTPException(status_code=404, detail="Ресурс не найден")
    if not has_access(user.clearance, resource.classification):
        log.warning("access_denied login=%s resource_id=%s", user.login, resource.id)
        raise HTTPException(status_code=403, detail="Отказано: уровень допуска недостаточен")
    log.info("access_granted login=%s resource_id=%s", user.login, resource.id)
    return {"id":resource.id,"name":resource.name,"classification":resource.classification,"content":resource.description}
