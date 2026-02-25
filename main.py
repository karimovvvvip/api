from fastapi import FastAPI, HTTPException
import uvicorn

app = FastAPI()

users = [
    {"user_id": 1, "full_name": "Azizbek", "number": 1234,  "country": "BAA"},
    {"user_id": 2, "full_name": "Sbir", "number": 1264,  "country": "TUR"},
    {"user_id": 3, "full_name": "Jobir", "number": 1834,  "country": "RUS"},
    {"user_id": 4, "full_name": "Toxir", "number": 1034,  "country": "UZB"},
    {"user_id": 5, "full_name": "Toxirjon", "number": 1235,  "country": "ENG"}
]

@app.get("/")
def get_users()-> list:
    return users
@app.get("/users/{user_id}/")
def view_by_user_id(user_ids: int) -> dict:
    for user in users:
        if user.get('user_id') == user_ids:
            return user
    raise HTTPException(status_code=404, detail='User not found!!!')

@app.get("/users/country/{country}/")
def get_users_by_country(country: str) -> dict:
    for user in users:
        if user['country'].lower() == country.lower():
            return user
    raise HTTPException(status_code=404, detail="User Not Found")

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True, port=8002)