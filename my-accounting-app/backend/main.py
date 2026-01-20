from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import datetime
import uvicorn

# === 1. 数据库设置 ===
from sqlalchemy import create_engine, Column, Integer, String, Float, Date
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

SQLALCHEMY_DATABASE_URL = "sqlite:///./bills.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class BillModel(Base):
    __tablename__ = "bills"
    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float)
    category = Column(String)
    record_date = Column(Date)
    note = Column(String)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# === 2. Pydantic 模型 ===
class BillSchema(BaseModel):
    amount: float
    category: str
    record_date: datetime.date = Field(default_factory=datetime.date.today)
    note: str = ""

    class Config:
        orm_mode = True

# === 3. FastAPI 应用 ===
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# === 4. 接口实现 ===

@app.get("/")
def read_root():
    return {"message": "你的记账本已连接数据库！"}

# 增
@app.post("/add-bill")
def create_bill(bill: BillSchema, db: Session = Depends(get_db)):
    db_bill = BillModel(
        amount=bill.amount,
        category=bill.category,
        record_date=bill.record_date,
        note=bill.note
    )
    db.add(db_bill)
    db.commit()
    db.refresh(db_bill)
    return {"status": "success", "id": db_bill.id}

# 删
@app.delete("/delete-bill/{bill_id}")
def delete_bill(bill_id: int, db: Session = Depends(get_db)):
    bill = db.query(BillModel).filter(BillModel.id == bill_id).first()
    if bill is None:
        raise HTTPException(status_code=404, detail="找不到这条账单")
    db.delete(bill)
    db.commit()
    return {"status": "success"}

# === 新增功能 ===

# 改 (Update)
@app.put("/update-bill/{bill_id}")
def update_bill(bill_id: int, bill_update: BillSchema, db: Session = Depends(get_db)):
    # 1. 查
    db_bill = db.query(BillModel).filter(BillModel.id == bill_id).first()
    if not db_bill:
        raise HTTPException(status_code=404, detail="找不到这条账单")
    
    # 2. 改 (只更新用户提交的内容，日期如果不传可以用原来的，这里简单处理全部更新)
    db_bill.amount = bill_update.amount
    db_bill.category = bill_update.category
    db_bill.note = bill_update.note
    # 如果你也想支持修改日期，可以把下面这行加上，前提是前端传了日期
    # db_bill.record_date = bill_update.record_date 

    # 3. 存
    db.commit()
    db.refresh(db_bill)
    return {"status": "success", "message": "修改成功"}

# 查 (Search - 支持搜索)
@app.get("/bills")
def get_bills(q: str = None, db: Session = Depends(get_db)):
    # 基础查询
    query = db.query(BillModel)
    
    # 如果用户传了 q (搜索词)，我们就过滤一下
    if q:
        # filter(BillModel.category.contains(q)) 表示分类里包含这个词
        # 或者 备注里包含这个词
        query = query.filter(
            (BillModel.category.contains(q)) | (BillModel.note.contains(q))
        )
    
    return query.all()

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
