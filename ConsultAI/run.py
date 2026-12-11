import subprocess,sys,os,time
from pathlib import Path
os.chdir(Path(__file__).parent)
for line in Path('.env').read_text().splitlines() if Path('.env').exists() else []:
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);os.environ.setdefault(k,v)
commands=[[sys.executable,'-m','uvicorn','main:app','--app-dir','task1-knowledge-brain','--port','8001'],['node','--experimental-strip-types','task2-inbox-agent/server.ts'],[sys.executable,'-m','uvicorn','main:app','--app-dir','task3-meeting-to-scope','--port','8003'],[sys.executable,'-m','uvicorn','gateway:app','--port','8000']]
ps=[subprocess.Popen(c) for c in commands]
try:
 print('ConsultAI: http://127.0.0.1:8000',flush=True)
 while all(p.poll() is None for p in ps):time.sleep(1)
finally:
 for p in ps:p.terminate()
