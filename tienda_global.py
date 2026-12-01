import http.server
import socketserver
from datetime import datetime

PORT = 8080
WHATSAPP = "529981985930"

IDIOMAS = {
    "es": {
        "titulo": "🌐 Acceso Global Instantáneo",
        "subtitulo": "Selecciona tu paquete y recibe tu código al instante por WhatsApp.",
        "p1": "Paquete Básico",
        "p2": "Paquete Pro",
        "p3": "Paquete VIP",
        "btn": "COMPRAR AHORA",
        "msg": "Hola, quiero comprar el "
    },
    "en": {
        "titulo": "🌐 Instant Global Access",
        "subtitulo": "Select your package and get your code instantly via WhatsApp.",
        "p1": "Basic Package",
        "p2": "Pro Package",
        "p3": "VIP Package",
        "btn": "BUY NOW",
        "msg": "Hello, I want to buy the "
    },
    "pt": {
        "titulo": "🌐 Acesso Global Instantâneo",
        "subtitulo": "Selecione seu pacote e receba seu código na hora pelo WhatsApp.",
        "p1": "Pacote Básico",
        "p2": "Pacote Pro",
        "p3": "Pacote VIP",
        "btn": "COMPRAR AGORA",
        "msg": "Olá, quero comprar o "
    }
}

class GlobalHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        lang = self.headers.get("Accept-Language", "en").split(",")[0].split("-")[0].lower()
        t = IDIOMAS.get(lang, IDIOMAS["en"])
        tag = lang.upper() if lang in IDIOMAS else "EN (Global)"

        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()

        html = f"""<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{t['titulo']}</title>
<style>
  body {{ background:#090d16; color:#f8fafc; font-family:system-ui,sans-serif; text-align:center; padding:25px 15px; margin:0; }}
  .badge {{ background:#0284c7; padding:5px 12px; border-radius:20px; font-size:12px; font-weight:bold; }}
  h1 {{ color:#38bdf8; font-size:24px; margin:15px 0 8px; }}
  p {{ color:#cbd5e1; font-size:15px; margin-bottom:25px; }}
  .grid {{ display:flex; flex-direction:column; gap:15px; max-width:400px; margin:auto; }}
  .card {{ background:#1e293b; padding:20px; border-radius:14px; border:1px solid #334155; }}
  .price {{ font-size:28px; font-weight:800; color:#22c55e; margin:10px 0; }}
  .btn {{ display:block; background:#22c55e; color:#052e16; font-weight:800; padding:12px; border-radius:8px; text-decoration:none; }}
</style>
</head>
<body>
  <span class="badge">🌍 AUTO-IDIOMA: {tag}</span>
  <h1>{t['titulo']}</h1>
  <p>{t['subtitulo']}</p>
  <div class="grid">
    <div class="card">
      <div>{t['p1']}</div>
      <div class="price">$299 MXN</div>
      <a class="btn" href="https://wa.me{WHATSAPP}?text={t['msg']}{t['p1']}%20($299)">{t['btn']}</a>
    </div>
    <div class="card">
      <div>{t['p2']}</div>
      <div class="price">$599 MXN</div>
      <a class="btn" href="https://wa.me{WHATSAPP}?text={t['msg']}{t['p2']}%20($599)">{t['btn']}</a>
    </div>
    <div class="card">
      <div>{t['p3']}</div>
      <div class="price">$799 MXN</div>
      <a class="btn" href="https://wa.me{WHATSAPP}?text={t['msg']}{t['p3']}%20($799)">{t['btn']}</a>
    </div>
  </div>
</body>
</html>"""
        self.wfile.write(html.encode("utf-8"))
        hora = datetime.now().strftime("%H:%M:%S")
        print(f"[{hora}] 🌍 Cliente conectado | Idioma: {tag}")

    def log_message(self, format, *args):
        pass

print("\033[92m🚀 TIENDA GLOBAL ACTIVA EN LOCAL (http://localhost:8080)\033[0m")
with socketserver.TCPServer(("", PORT), GlobalHandler) as httpd:
    httpd.serve_forever()
