import http.server,os,subprocess,mimetypes,urllib.parse
H='/home/claude'
class S(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.0'
    def log_message(s,*a): pass
    def do_GET(s):
        p=urllib.parse.unquote(s.path.split('?')[0]).lstrip('/') or 'index.html';d=None
        if p.startswith('dosyalar3/') and os.path.isfile(H+'/'+p): d=open(H+'/'+p,'rb').read()
        elif os.path.isfile(H+'/dz/web/'+p): d=open(H+'/dz/web/'+p,'rb').read()
        else:
            r,f=(p.split('/',1) if p.split('/')[0] in('dosyalar','dosyalar2') else ('oogretmen1-tech.github.io',p));q=subprocess.run(['git','-C',f'{H}/{r}','show','HEAD:'+f],capture_output=True);d=q.stdout if q.returncode==0 else None
        if d is None: s.send_response(404);s.end_headers();return
        s.send_response(200);s.send_header('Content-Type',mimetypes.guess_type(p)[0] or 'application/octet-stream');s.end_headers();s.wfile.write(d)
http.server.ThreadingHTTPServer(('127.0.0.1',8123),S).serve_forever()
