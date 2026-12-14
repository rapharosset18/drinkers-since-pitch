# Serves the preview folder and saves POSTed recordings (/save?name=x) into the clips folder.
import http.server, sys, os, urllib.parse
ROOT, OUT, PORT = sys.argv[1], sys.argv[2], int(sys.argv[3])
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=ROOT,**k)
    def do_POST(s):
        q=urllib.parse.parse_qs(urllib.parse.urlparse(s.path).query)
        name=q['name'][0].replace('..',''); n=int(s.headers['Content-Length'])
        open(os.path.join(OUT,name),'wb').write(s.rfile.read(n))
        s.send_response(200); s.send_header('Content-Type','text/plain'); s.end_headers(); s.wfile.write(b'ok')
http.server.ThreadingHTTPServer(('127.0.0.1',PORT),H).serve_forever()
