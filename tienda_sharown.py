import http.server
import socketserver
from datetime import datetime
from urllib.parse import urlparse, parse_qs

PORT = 8080
WHATSAPP = "529981985930"
MARCA = "COMPANY SHAROWN"

LINK_MP_299 = f"https://wa.me{WHATSAPP}?text=Hola,%20quiero%20pagar%20el%20Paquete%20Inicial%20($299%20MXN)"
LINK_MP_599 = f"https://wa.me{WHATSAPP}?text=Hola,%20quiero%20pagar%20el%20Paquete%20Profesional%20($599%20MXN)"
LINK_MP_799 = f"https://wa.me{WHATSAPP}?text=Hola,%20quiero%20pagar%20el%20Paquete%20VIP%20($799%20MXN)"

IDIOMAS = {
    "es": {"t": "Acceso Digital Inmediato", "s": "Elige tu paquete. Pago único, conexión segura y activación al instante.", "p1": "Paquete Inicial", "p2": "Paquete Profesional", "p3": "Paquete VIP", "btn": "💳 PAGAR AHORA", "wa": "💬 WHATSAPP"},
    "en": {"t": "Instant Digital Access", "s": "Choose your package. One-time payment, secure connection and instant activation.", "p1": "Starter Package", "p2": "Pro Package", "p3": "VIP Package", "btn": "💳 PAY NOW", "wa": "💬 WHATSAPP"},
    "pt": {"t": "Acesso Digital Imediato", "s": "Escolha seu pacote. Pagamento único, conexão segura e ativação na hora.", "p1": "Pacote Inicial", "p2": "Pacote Profissional", "p3": "Pacote VIP", "btn": "💳 PAGAR AGORA", "wa": "💬 WHATSAPP"}
}

class ReusableServer(socketserver.TCPServer):
    allow_reuse_address = True

class TiendaHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        if "lang" in params and params["lang"][0] in IDIOMAS:
            lang = params["lang"][0]
        else:
            accept = self.headers.get("Accept-Language", "en").split(",")[0].split("-")[0].lower()
            lang = accept if accept in IDIOMAS else "en"

        t = IDIOMAS[lang]
        hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ip = self.headers.get("X-Forwarded-For", self.client_address[0])
        with open("clientes_reales.txt", "a", encoding="utf-8") as f:
            f.write(f"[{hora}] Visita segura IP: {ip} | Idioma: {lang.upper()}\n")

        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.end_headers()

        html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{MARCA}</title>
<style>
  body {{ background:#090d16; color:#fff; font-family:sans-serif; text-align:center; padding:20px 15px; margin:0; }}
  .langs {{ margin-bottom:15px; }}
  .langs a {{ color:#94a3b8; text-decoration:none; background:#1e293b; padding:5px 10px; border-radius:15px; font-size:12px; margin:0 3px; }}
  .marca {{ color:#38bdf8; font-weight:bold; letter-spacing:3px; font-size:14px; }}
  h1 {{ font-size:24px; margin:10px 0; }}
  .box {{ background:#161e31; border:1px solid #283552; border-radius:14px; padding:20px; max-width:380px; margin:15px auto; }}
  .precio {{ font-size:32px; font-weight:bold; color:#22c55e; margin:10px 0; }}
  .btn {{ display:block; background:#009ee3; color:#fff; font-weight:bold; padding:13px; border-radius:8px; text-decoration:none; margin-top:10px; }}
  .btn-wa {{ display:block; background:#22c55e; color:#000; font-weight:bold; padding:11px; border-radius:8px; text-decoration:none; margin-top:8px; font-size:14px; }}
</style>
</head>
<body>
  <div class="langs">
    <a href="?lang=es">🇲🇽 ES</a>
    <a href="?lang=en">🇺🇸 EN</a>
    <a href="?lang=pt">🇧🇷 PT</a>
  </div>
  <div class="marca">🛡️ {MARCA} 🛡️</div>
  <h1>{t['t']}</h1>
  <p style="color:#94a3b8; max-width:400px; margin:0 auto 20px;">{t['s']}</p>
  <div class="box">
    <div>{t['p1']}</div>
    <div class="precio">$299 MXN</div>
    <a class="btn" href="{LINK_MP_299}">{t['btn']}</a>
    <a class="btn-wa" href="https://wa.me{WHATSAPP}?text=Info%20{t['p1']}%20($299)">{t['wa']}</a>
  </div>
  <div class="box">
    <div>{t['p2']}</div>
    <div class="precio">$599 MXN</div>
    <a class="btn" href="{LINK_MP_599}">{t['btn']}</a>
    <a class="btn-wa" href="https://wa.me{WHATSAPP}?text=Info%20{t['p2']}%20($599)">{t['wa']}</a>
  </div>
  <div class="box">
    <div>{t['p3']}</div>
    <div class="precio">$799 MXN</div>
    <a class="btn" href="{LINK_MP_799}">{t['btn']}</a>
    <a class="btn-wa" href="https://wa.me{WHATSAPP}?text=Info%20{t['p3']}%20($799)">{t['wa']}</a>
  </div>
</body>
</html>"""
        self.wfile.write(html.encode("utf-8"))

    def log_message(self, format, *args):
        pass

with ReusableServer(("", PORT), TiendaHandler) as httpd:
    httpd.serve_forever()
