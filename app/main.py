from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal, engine, Base
from app import crud, schemas

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/advertisement", response_model=schemas.AdvertisementResponse)
def create_ad(ad: schemas.AdvertisementCreate, db: Session = Depends(get_db)):
    return crud.create_advertisement(db, ad)


@app.get("/advertisement/{advertisement_id}", response_model=schemas.AdvertisementResponse)
def get_ad(advertisement_id: int, db: Session = Depends(get_db)):
    ad = crud.get_advertisement(db, advertisement_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return ad


@app.patch("/advertisement/{advertisement_id}", response_model=schemas.AdvertisementResponse)
def update_ad(advertisement_id: int, ad_update: schemas.AdvertisementUpdate, db: Session = Depends(get_db)):
    ad = crud.update_advertisement(db, advertisement_id, ad_update)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return ad


@app.delete("/advertisement/{advertisement_id}")
def delete_ad(advertisement_id: int, db: Session = Depends(get_db)):
    ad = crud.delete_advertisement(db, advertisement_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return {"status": "deleted"}


@app.get("/advertisement")
def search_ads(title: str = None, author: str = None, price: int = None, db: Session = Depends(get_db)):
    return crud.search_ads(db, title, author, price)