from fastapi import FastAPI, Depends, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.deps import get_db, init_db
from app.crud import create_request, take_request
from app.models import User, Request as RequestModel, StatusEnum

init_db()
app = FastAPI()
templates = Jinja2Templates(directory="app/templates")

# Простая авторизация через query param user_id
def get_current_user(user_id: int = 1, db: Session = Depends(get_db)):
    return db.query(User).filter(User.id == user_id).first()

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("create_request.html", {"request": request})

@app.post("/create_request")
def create_request_form(
    request: Request,
    clientName: str = Form(...),
    phone: str = Form(...),
    address: str = Form(...),
    problemText: str = Form(...),
    db: Session = Depends(get_db),
):
    class Data:
        def dict(self): return {"clientName": clientName, "phone": phone, "address": address, "problemText": problemText}
    create_request(db, Data())
    return RedirectResponse("/", status_code=303)

@app.get("/dispatcher", response_class=HTMLResponse)
def dispatcher_panel(request: Request, db: Session = Depends(get_db)):
    requests = db.query(RequestModel).all()
    masters = db.query(User).filter(User.role == "master").all()
    return templates.TemplateResponse("dispatcher_panel.html", {"request": request, "requests": requests, "masters": masters})

@app.post("/assign/{request_id}")
def assign_request(request_id: int, master_id: int = Form(...), db: Session = Depends(get_db)):
    req = db.query(RequestModel).filter(RequestModel.id == request_id).first()
    req.assignedTo_id = master_id
    req.status = StatusEnum.assigned
    db.commit()
    return RedirectResponse("/dispatcher", status_code=303)

@app.post("/cancel/{request_id}")
def cancel_request(request_id: int, db: Session = Depends(get_db)):
    req = db.query(RequestModel).filter(RequestModel.id == request_id).first()
    req.status = StatusEnum.canceled
    db.commit()
    return RedirectResponse("/dispatcher", status_code=303)

@app.get("/master/{master_id}", response_class=HTMLResponse)
def master_panel(master_id: int, request: Request, db: Session = Depends(get_db)):
    requests = db.query(RequestModel).filter(RequestModel.assignedTo_id == master_id).all()
    return templates.TemplateResponse("master_panel.html", {"request": request, "requests": requests, "master_id": master_id})

@app.post("/take/{request_id}/{master_id}")
def take_request_action(request_id: int, master_id: int, db: Session = Depends(get_db)):
    take_request(db, request_id, master_id)
    return RedirectResponse(f"/master/{master_id}", status_code=303)

@app.post("/done/{request_id}")
def done_request(request_id: int, db: Session = Depends(get_db)):
    req = db.query(RequestModel).filter(RequestModel.id == request_id).first()
    req.status = StatusEnum.done
    db.commit()
    return RedirectResponse(f"/master/{req.assignedTo_id}", status_code=303)