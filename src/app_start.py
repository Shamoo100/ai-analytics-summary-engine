import os, time
from dotenv import load_dotenv
load_dotenv()
print('Starting app container for development...')
print('POSTGRES_HOST', os.getenv('POSTGRES_HOST'))
time.sleep(1)
print('Done. Replace src/app_start.py with your service start command (uvicorn)')
