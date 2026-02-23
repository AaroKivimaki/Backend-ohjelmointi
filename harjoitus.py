from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 0, "name": "Holy Fuck", "writer": "Aaro"},
    {"id": 1, "name": "Fuck Shit", "writer": "Matti"},
    {"id": 2, "name": "Return to fuck shit", "writer": "Santtu"},
]


@app.get("/books")
def get_books(writer: str | None = None):
    if writer:
        return [s for s in books if s["writer"] == writer]
    return books


@app.get("/books/{book_id}")
def get_book_by_id(book_id: int):
    return [s for s in books if s["id"] == book_id][0]
