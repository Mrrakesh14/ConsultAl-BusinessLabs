import httpx
from fastapi import FastAPI,Request,Response,HTTPException
from fastapi.responses import FileResponse
app=FastAPI()
@app.get('/')
def home():return FileResponse('ui/index.html')
@app.api_route('/api/{service}/{path:path}',methods=['GET','POST'])
async def proxy(service:str,path:str,request:Request):
 port={'brain':8001,'inbox':8002,'scope':8003}.get(service)
 if not port:raise HTTPException(404)
 async with httpx.AsyncClient(timeout=600) as h:
  try:r=await h.request(request.method,f'http://127.0.0.1:{port}/{path}',content=await request.body(),headers={'Content-Type':'application/json'})
  except httpx.HTTPError:raise HTTPException(503,'Service unavailable')
 return Response(r.content,status_code=r.status_code,media_type='application/json')
