from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db, Base, engine
from sqlalchemy import text
from model import UserModel
from schema import UserRequestDTO
import user_services


app = FastAPI(
    title="Manager Users"
)

Base.metadata.create_all(bind = engine)

@app.get("/stest-connection")
def test_connection(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "message": "Kết nối thành công!"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Không thể kết nối!: {str(e)}")
    
@app.post("/users", tags=["Users"], status_code = status.HTTP_201_CREATED)
def add_user(user: UserRequestDTO, db: Session = Depends(get_db)):
    db_user = user_services.create_user(db, user)

    if not db_user:
        raise HTTPException(status_code=404, detail="Thêm dữ liệu không thành công!")
    
    return {
        "status_code": 201,
        "message": "Thêm thành công!",
        "data": db_user
    }

@app.get("/users/{user_id}", tags=["Users"], status_code=status.HTTP_200_OK)
def get_user(user_id: int, db: Session = Depends(get_db)):
    db_user = user_services.get_user(db, user_id)
    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID Not Found!")
    return {
        "status_code": 200,
        "message": "Lấy thành công User theo ID!",
        "data": db_user
    }

@app.put("/users/{user_id}", tags=["Users"])
def update_user(user_id: int, user: UserRequestDTO, db: Session = Depends(get_db)):
    db_user = user_services.update_user(db, user_id, user)
    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cập nhật thất bại!")
    return {
        "status_code": 200,
        "message": "Cập nhật thành công User theo ID!",
        "data": db_user
    }

@app.delete("/users/{user_id}", tags=["User"])
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = user_services.delete_user(db, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User không tồn tại")
    return {
        "status_code": 200,
        "message": "Xóa thành công User theo ID!",
        "data": db_user
    }