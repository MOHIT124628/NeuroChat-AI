from fastapi import APIRouter,Depends,UploadFile,File
from sqlalchemy.orm import Session
from agent import agent
from database import crud
from database.db import SessionLocal
from database.models import Conversation,Message

router=APIRouter()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/conversation")
def create_convo(db:Session=Depends(get_db)):
    return crud.create_conversation(db)

@router.post("/chat/{conversation_id}")
def chat(conversation_id:int,query:str,db:Session=Depends(get_db)):
    history=crud.get_message(db,conversation_id)
    crud.add_message(db,conversation_id,"user",query)
    response=agent(query,history)
    crud.add_message(db,conversation_id,"assistant",response)
    return{"response":response}

@router.get("/messages/{conversation_id}")
def get_messages(conversation_id: int,db:Session=Depends(get_db)):
    return crud.get_message(db,conversation_id)

@router.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    content = await file.read()

    # Save temporarily
    with open(f"temp_{file.filename}", "wb") as f:
        f.write(content)

    return {"message": "PDF uploaded"}

@router.get("/conversations")
def get_conversations(db: Session = Depends(get_db)):
    return db.query(Conversation).all()

@router.delete("/conversation/{conversation_id}")
def delete_conversation(conversation_id: int, db: Session = Depends(get_db)):
    db.query(Message).filter(Message.conversation_id == conversation_id).delete()
    db.query(Conversation).filter(Conversation.id == conversation_id).delete()
    db.commit()
    return {"message": "Conversation deleted"}