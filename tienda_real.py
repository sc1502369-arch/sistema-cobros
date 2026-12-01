import http.server
import socketserver
from datetime import datetime
from urllib.parse import urlparse, parse_qs

PORT = 8080
WHATSAPP = "529981985930"
MARCA = "COMPANY SHAROWN"

# Pega aquí tus links reales de cobro de Mercado Pago cuando los tengas
MP_299 = f"https://wa.me{WHATSAPP}?text=Hola,%20quiero%20el%20link%20de%20Mercado%20Pago%20para%20el%20Paquete%20Basico%20($299)"
MP_599 = f"https://wa.me{WHATSAPP}?text=Hola,%20quiero%20el%20link%20de%20Mercado%20Pago%20para%20el%20Paquete%20Pro%20($599)"
MP_799 = f"https://wa.me{WHATSAPP}?text=Hola,%20quiero%20el%20link%20de%20Mercado%20Pago%20para%20el%20Paquete%20VIP%20($799)"

IDIOMAS = {
    "es": {"t": "Acceso Digital Inmediato", "s": "Elige tu paquete y recíbelo al instante.", "p1": "Paquete Básico", "p2": "Paquete Pro", "p3": "Paquete VIP", "btn": "COMPRAR AHORA"},
    "en": {"t": "Instant Digital Access", "s": "Choose your package and get it immediately.", "p1": "Basic Package", "p2": "Pro Package", "p3": "VIP Package", "btn": "BUY NOW"},
    "pt": {"t": "Acesso Digital Imediato", "s": "Escolha seu pacote e receba na hora.", "p1": "Pacote Básico", "p2": "Pacote Pro", "p3": "Pacote VIP", "btn": "COMPRAR AGORA"}
}

class ReusableServer(socketserver.TCPServer):
    allow_reuse_address = True

class TiendaHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        lang = self.headers.get("Accept-Language", "en").split(",")[0].split("-")[0].lower()
        t = IDIOMAS.get(lang, IDIOMAS["en"])
        ip_cliente = self.headers.get("X-Forwarded-For", self.client_address[0])
        hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Guarda un registro real en tu teléfono cada vez que entra un visitante
        with open("registro_visitas.txt", "a", encoding="utf-8") as f:
            f.write(f"[{hora}] Visita real desde IP: {ip_cliente} | Idioma: {lang.upper()}\n")

        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()

        html = f"""<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{MARCA}</title>
<style>
  body {{ background:#0b0f19; color:#fff; font-family:sans-serif; text-align:center; padding:20px; margin:0; }}
  .marca {{ color:#38bdf8; font-weight:bold; letter-spacing:2px; font-size:14px; }}
  h1 {{ font-size:24px; margin:10px 0; }}
  .box {{ background:#161e31; border:1px solid #283552; border-radius:12px; padding:20px; max-width:380px; margin:15px auto; }}
  .precio {{ font-size:30px; font-weight:bold; color:#22c55e; margin:10px 0; }}
  .btn {{ display:block; background:#22c55e; color:#000; font-weight:bold; padding:12px; border-radius:8px; text-decoration:none; margin-top:10px; }}
</style>
</head>
<body>
  <div class="marca">{MARCA}</div>
  <h1>{t['t']}</h1>
  <p style="color:#94a3b8;">{t['s']}</p>
  <div class="box">
    <div>{t['p1']}</div>
    <div class="precio">$299 MXN</div>
    <a class="btn" href="{MP_299}">{t['btn']}</a>
  </div>
  <div class="box">
    <div>{t['p2']}</div>
    <div class="precio">$599 MXN</div>
    <a class="btn" href="{MP_599}">{t['btn']}</a>
  </div>
  <div class="box">
    <div>{t['p3']}</div>
    <div class="precio">$799 MXN</div>
    <a class="btn" href="{MP_799}">{t['btn']}</a>
  </div>
</body>
</html>"""
        self.wfile.write(html.encode("utf-8"))

    def log_message(self, format, *args):
        pass

with ReusableServer(("", PORT), TiendaHandler) as httpd:
    httpd.serve_forever()
