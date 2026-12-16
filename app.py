from fastapi import FastAPI
app=FastAPI(title='NoteTal')
@app.get('/api/health')
def h(): return {'status':'ok','node':'NoteTal'}
