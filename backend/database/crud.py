from .models import Conversation,Message

def create_conversation(db):
    convo=Conversation()
    db.add(convo)
    db.commit()
    db.refresh(convo)
    return convo

def add_message(db,conversation_id,role,content):
    msg=Message(
    conversation_id=conversation_id,
    role=role,
    content=content,
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg

def get_message(db,conversation_id):
    messages=db.query(Message).filter(
        Message.conversation_id==conversation_id
    ).all()

    return[
        {"role":m.role,"content":m.content}
        for m in messages
    ]