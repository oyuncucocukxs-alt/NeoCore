from fastapi import FastAPI
from runtime import run_code

app = FastAPI()

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.post('/run')
def run(payload: dict):
    return run_code(payload['code'])
