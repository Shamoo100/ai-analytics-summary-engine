from fastapi import FastAPI
import os
app = FastAPI(title='Starter API')
@app.get('/health')
def health():
    return {'status':'ok','app':'ai-analytics-summary-engine'}
