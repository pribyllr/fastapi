from fastapi import APIRouter, HTTPException
from models.user import User, UserResponse
from typing import List

router = APIRouter()

# Sample user data
users: List[User] = [
    User(id=1, username="alice", email="alice@example.com"),
    User(id=2, username="bob", email="bob@example.com"),
    User(id=3, username="charlie", email="charlie@example.com"),
]

@router.get("/", response_model=List[UserResponse])
def get_users():
    return users

@router.get("/{id}", response_model=UserResponse)
def get_user_by_id(id: int):
    for user in users:
        if user.id == id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

@router.post("/", status_code=201)
def create_user(user: User):
    if user.username in [u.username for u in users]:
        raise HTTPException(status_code=400, detail="Username already exists")
    if user.email in [u.email for u in users]:
        raise HTTPException(status_code=400, detail="Email already exists")
    if user.id in [u.id for u in users]:
        raise HTTPException(status_code=400, detail="User ID already exists")
    
    users.append(user)
    return {"username": user.username, "email": user.email}

@router.delete("/{id}", status_code=204)
def delete_user(id: int):
    for user in users:
        if user.id == id:
            users.remove(user)
            return
    raise HTTPException(status_code=404, detail="User not found")
