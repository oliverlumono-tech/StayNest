from fastapi import FastAPI, status, HTTPException
from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title ="Rent a Room", 
    description="Book your ideal room with ease", 
    version="1.0.0",
    contact={
        "name": "Boris Enterprises LTD",
        "email": "boris@example.com"
    }
)
app.mount('/assets', StaticFiles(directory='assets'), name='assets')

apartments = {
        'id': 1,
        'name': 'Sunny 2-bedroom apartment',
        'price_per_night': 200,
        'bedrooms': 2,
        'bathrooms': 1.5
    }

house = {
        'id': 2,
        'name': 'Cozy 3-bedroom house',
        'price_per_night': 300,
        'bedrooms': 3,
        'bathrooms': 2.5
    }

studio = {
        'id': 3,
        'name': 'Modern studio near museum',
        'price_per_night': 150,
        'bedrooms': 1,
        'bathrooms': 1
    }


@app.get("/", status_code=200)
def root():
    return {"message": "welcome to rent a Room"}

@app.get("/rooms", status_code=status.HTTP_200_OK)
def get_rooms():
    return [apartments, house, studio]

def do_something():
    print('Random dtuff')
    print('do something')

@app.get('/rooms/{room_id}', status_code=status.HTTP_200_OK)
def get_room(room_id: int):
    for room in [apartments, house, studio]:
        if room['id'] == room_id:
            do_something()
            return room

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")

