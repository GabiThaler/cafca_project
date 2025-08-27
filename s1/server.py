from unittest import result

import meneger
from fastapi import FastAPI
import uvicorn


app = FastAPI()
mmm = meneger.Meneger()

@app.get("/")

def read_root():
    return {"Hello": "World"}



@app.get("/get_all_data")

def get_all_data():
    result=mmm.get_all_data()
    return {"data":result}


@app.get("/lesiner")
def read_root():
    mmm.lesiner()
    return {"lesening":"11"}



if __name__ == "__main__":
    uvicorn.run("server:app", host="127.0.0.1", port=8001, reload=True)