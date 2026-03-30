from fastapi import FastAPI
from sqlmodel import SQLModel

app = FastAPI()


bands = [
    {
        "name": "Electric callboys",
        "founding_date": 2010,
        "releases": {"release_name": "We got the moves", "release_year": 2018},
    },
    {
        "name": "VIIVI",
        "founding_date": 2018,
        "releases": {"release_name": "USA", "release_year": 2019},
    },
]


class BandBase(SQLModel):
    founding_date: int
    release_name: str
    release_year: int


class BandDb(BandBase):
    name: str


class BandIn(BandBase):
    pass


@app.get("/bands", response_model=list[BandDb])
def get_all_bands():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
