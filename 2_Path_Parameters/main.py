from fastapi import FastAPI
import json

#make a function that can read the values from the patien.json
def load_data():
    with open(r"D:\Study Folder\Ayush ahirrao study Folder\FastApi\2_Path_Parameters\patient.json", "r", encoding="utf-8") as f:
        return json.load(f)

app = FastAPI()

@app.get('/')   
def home():
    return'Hey, welcome to patient management system!!! use this /patient_data{patient_id} to access the specific record!'


#path parameters are dynamic segments of a URL path used to identify a specific resource or value.
@app.get('/patient_data/{patient_id}')
def patient_data(patient_id : str):

    data = load_data() 

    if patient_id in data:
        return data[patient_id]
    else:
        return 'Patient Data is not found!!!'