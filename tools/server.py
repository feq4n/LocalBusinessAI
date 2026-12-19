#!/usr/bin/env python3
import json, os
from datetime import datetime, timezone
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DB=ROOT/'data'/'batches.json'
def read():
 try:return json.loads(DB.read_text('utf8'))
 except Exception:return []
def write(rows):
 DB.parent.mkdir(exist_ok=True); DB.write_text(json.dumps(rows,ensure_ascii=False,indent=2),'utf8')
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(ROOT/'dashboard'),**kw)
 def send_json(self,obj,status=200):
  b=json.dumps(obj,ensure_ascii=False).encode();self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
 def do_GET(self):
  if self.path=='/api/batches':return self.send_json(read())
  return super().do_GET()
 def do_POST(self):
  if self.path!='/api/batches':return self.send_error(404)
  try:
   data=json.loads(self.rfile.read(int(self.headers.get('Content-Length','0')))); industry=str(data.get('industry','')).strip();city=str(data.get('city','')).strip();count=int(data.get('count',5))
   if not industry or not city or not 1<=count<=50: raise ValueError('Sektör, şehir ve 1–50 arası sayı gerekli.')
   rows=read();row={'id':len(rows)+1,'industry':industry[:100],'city':city[:100],'count':count,'created':datetime.now(timezone.utc).isoformat(),'status':'queued','note':'Elle araştırma ve doğrulama bekliyor. Otomatik iletişim kapalı.'};rows.append(row);write(rows);return self.send_json(row,201)
  except Exception as e:return self.send_json({'error':str(e)},400)
if __name__=='__main__':
 port=int(os.getenv('PORT','4310'));print(f'LocalBusiness AI: http://127.0.0.1:{port}');ThreadingHTTPServer(('0.0.0.0',port),Handler).serve_forever()
