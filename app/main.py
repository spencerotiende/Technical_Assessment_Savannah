from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Response
from prometheus_fastapi_instrumentator import Instrumentator
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import Base, engine, get_db


@asynccontextmanager
async def lifespan(app: FastAPI):

    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Sample Task API", lifespan=lifespan)

Instrumentator().instrument(app).expose(app, include_in_schema=False)


@app.get("/")
def index():
    return {"service": "sample-task-api", "status": "ok"}


@app.get("/health")
def health(response: Response, db: Session = Depends(get_db)):
    """Liveness plus database reachability, used by deploy checks and alerting."""
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        response.status_code = 503
        return {"status": "unhealthy", "database": "unreachable"}
    return {"status": "healthy", "database": "reachable"}


@app.post("/users", response_model=schemas.UserOut, status_code=201)
def create_user(payload: schemas.UserCreate, db: Session = Depends(get_db)):
    user = models.User(email=payload.email, name=payload.name)
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Email already registered")
    return user


@app.get("/users", response_model=list[schemas.UserOut])
def list_users(db: Session = Depends(get_db)):
    return db.scalars(select(models.User).order_by(models.User.id)).all()


@app.post(
    "/users/{user_id}/tasks", response_model=schemas.TaskOut, status_code=201
)
def create_task(
    user_id: int, payload: schemas.TaskCreate, db: Session = Depends(get_db)
):
    if db.get(models.User, user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")
    task = models.Task(user_id=user_id, title=payload.title)
    db.add(task)
    db.commit()
    return task


@app.get("/users/{user_id}/tasks", response_model=list[schemas.TaskOut])
def list_tasks(user_id: int, db: Session = Depends(get_db)):
    if db.get(models.User, user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db.scalars(
        select(models.Task)
        .where(models.Task.user_id == user_id)
        .order_by(models.Task.id)
    ).all()
