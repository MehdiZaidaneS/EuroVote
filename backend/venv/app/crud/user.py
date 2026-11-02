from sqlalchemy.orm import Session
from models.user import User

def create_user(db: Session, name: str):

    existing_user = db.query(User).filter(
        User.name == name
    ).first()

    if existing_user:
        return None

    new_user = User(name=name)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

def get_users(db: Session):
    return db.query(User).all()

def get_user(db: Session, id: str):
    return db.get(User, id)


