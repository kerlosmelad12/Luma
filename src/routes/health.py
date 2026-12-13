from fastapi import APIRouter,Depends
from helper import get_settings

health=APIRouter(
    prefix="/Luma/api/v1",
     tags=['api_v1','health']
  
)

@health.get('/')
async def welcome(app_settings=Depends(get_settings)):
    app_name = app_settings.APP_NAME
    version = app_settings.APP_VERSION
    desc = app_settings.APP_DESCRIPTION
        
    return {"app_name": app_name,
                "app_version": version,
                "desc": desc}
