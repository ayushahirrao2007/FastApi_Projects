from fastapi import FastAPI, HTTPException, Query

data = {
    'id' : [1, 2, 3, 4],
    'name' : ['ayush', 'jadeja', 'dhoni', 'rohit'],
    'age' : [18, 35, 45, 40],
    'role' : ['Dev', 'all-rounder', 'wk & Batsman', 'batsman'],
    'rating' : [8, 10, 10, 10]
}

app = FastAPI()


@app.get('/')
def home():
    return 'hey this is home!!!'


@app.get('/view/{patient_id}')
def view(patient_id : int):
    if patient_id in data['id']:
        idx = data['id'].index(patient_id)

        return {
            'id' : data['id'][idx],
            'name' : data['name'][idx],
            'age' : data['age'][idx],
            'role' : data['role'][idx],
            'rating' : data['rating'][idx]
        }

    else:
        raise HTTPException(404, detail='Not a Valid ID!!!')


@app.get('/sort')
def sort_patient(column : str = Query(..., description='Enter the column that you want to sort such as rating or age'), sort : str = Query('asc', description='select asc or desc')):

    valid_column = ['rating', 'age']

    if column not in valid_column:
        raise HTTPException(404, detail="error: Column not found!!!")

    if sort not in ['asc', 'desc']:
        raise HTTPException(404, detail='error: sorting mismatch')

    else:
        sort_data = True if sort == 'desc' else False
        indices = sorted(r  , key=lambda i: data[column][i], reverse=sort_data)
        sorted_data = [
            {
                'id' : data['id'][i],
                'name' : data['name'][i],
                'age' : data['age'][i],
                'role' : data['role'][i],
                'rating' : data['rating'][i]
            }
            for i in indices
        ]

    return sorted_data