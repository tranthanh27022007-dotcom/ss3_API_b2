from fastapi import FastAPI

app = FastAPI()

list_books = [
  {
    "id": 1,
    "title": "Python Basic",
    "author": "Nguyen Van A",
    "category": "programming",
    "year": 2022,
    "is_available": True
  },
  {
    "id": 2,
    "title": "Web API Design",
    "author": "Tran Van B",
    "category": "web",
    "year": 2021,
    "is_available": False
  }
]

@app.get('/books/available')
def get_lst():
    lst = []
    for i in list_books:
        if i['is_available'] is True:
            lst.append(i)
    return lst

@app.get('/books/borrowed')
def get_brn():
    lst = []
    for i in list_books:
        if i['is_available'] is False:
            lst.append(i)
    return lst