from fastapi import FastAPI, Depends, HTTPException
from database import get_db, Base, engine
from sqlalchemy import text
from sqlalchemy.orm import Session
from model import UserModel

app = FastAPI()

Base.metadata.create_all(bind = engine)

@app.get("/test-connection")
def test_connection(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "message": "Kết nối thành công!"
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Không kết nối được {str(e)}")