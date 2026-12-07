#import the FastApi from the framework

from fastapi import FastAPI

#Build the Object named 'app'.
app = FastAPI() 

@app.get('/')
def show():
    return 'Jai Shree Ram!!'

@app.get('/home')
def home():
    return 'This is home Page!'

