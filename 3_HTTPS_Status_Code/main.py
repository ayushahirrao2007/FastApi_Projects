from fastapi import FastAPI, Path, HTTPException
data = {
    'id' : [1,2,3,4],
    'name' : ['ayush', 'jadeja', 'dhoni', 'rohit'],
    'age' : [18, 35, 45, 40],
    'role' : ['Dev', 'all-rounder', 'wk & Batsman', 'batsman'],
    'rating' : [8, 10, 10, 10] 
}

app = FastAPI()

@app.get('/')
def home():
    return 'hey this is home'

@app.get('/show_recordes/{show_id}')
def show(show_id : int = Path(..., description='Here is all the records of the players and me', example='1')):
    if show_id in data['id']:
        idx = data['id'].index(show_id)
        return {
            'id' : data['id'][idx],
            'name' : data['name'][idx],
            'age' : data['age'][idx],
            'role' : data['role'][idx],
            'rating' : data['rating'][idx]
        }

    else:
        raise HTTPException(404, detail='User not found!!!')