import http.server
import socketserver
from datetime import datetime
from urllib.parse import urlparse, parse_qs

PORT = 8080
WHATSAPP = "529981985930"
MARCA = "COMPANY SHAROWN"

# Puedes cambiar estos enlaces por tus links reales de Mercado Pago cuando quieras
LINK_PAGO_299 = f"https://wa.me{WHATSAPP}?text=Hola,%20quiero%20pagar%20el%20Paquete%20Basico%20($299%20MXN)%20por%20Mercado%20Pago"
LINK_PAGO_599 = f"https://wa.me{WHATSAPP}?text=Hola,%20quiero%20pagar%20el%20Paquete%20Pro%20($599%20MXN)%20por%20Mercado%20Pago"
LINK_PAGO_799 = f"https://wa.me{WHATSAPP}?text=Hola,%20quiero%20pagar%20el%20Paquete%20VIP%20($799%20MXN)%20por%20Mercado%20Pago"

IDIOMAS = {
    "es": {
        "nombre": "Español",
        "eslogan": "Soluciones Digitales y Acceso Global Instantáneo",
        "sub": "Selecciona tu paquete. Activación rápida y atención personalizada 24/7.",
        "p1_t": "Paquete Inicial", "p1_d": "Acceso rápido + Código de activación",
        "p2_t": "Paquete Profesional", "p2_d": "Acceso completo + Soporte prioritario",
        "p3_t": "Paquete Empresarial VIP", "p3_d": "Todo incluido + Configuración global",
        "btn_mp": "💳 PAGAR AHORA",
        "btn_wa": "💬 PEDIR POR WHATSAPP",
        "garantia": "🔒 Conexión segura • Entrega inmediata a todo el mundo"
    },
    "en": {
        "nombre": "English",
        "eslogan": "Digital Solutions & Instant Global Access",
        "sub": "Choose your package. Fast activation and 24/7 personalized support.",
        "p1_t": "Starter Package", "p1_d": "Quick access + Activation code",
        "p2_t": "Pro Package", "p2_d": "Full access + Priority support",
        "p3_t": "VIP Business Package", "p3_d": "All-inclusive + Global setup",
        "btn_mp": "💳 PAY NOW",
        "btn_wa": "💬 ORDER ON WHATSAPP",
        "garantia": "🔒 Secure connection • Instant worldwide delivery"
    },
    "pt": {
        "nombre": "Português",
        "eslogan": "Soluções Digitais e Acesso Global Instantâneo",
        "sub": "Escolha seu pacote. Ativação rápida e suporte 24/7.",
        "p1_t": "Pacote Inicial", "p1_d": "Acesso rápido + Código de ativação",
        "p2_t": "Pacote Profissional", "p2_d": "Acesso completo + Suporte prioritário",
        "p3_t": "Pacote VIP Empresarial", "p3_d": "Tudo incluído + Configuração global",
        "btn_mp": "💳 PAGAR AGORA",
        "btn_wa": "💬 PEDIR NO WHATSAPP",
        "garantia": "🔒 Conexão segura • Entrega imediata para todo o mundo"
    },
    "fr": {
        "nombre": "Français",
        "eslogan": "Solutions Numériques et Accès Mondial Instantané",
        "sub": "Choisissez votre forfait. Activation rapide et support 24/7.",
        "p1_t": "Forfait Débutant", "p1_d": "Accès rapide + Code d'activation",
        "p2_t": "Forfait Pro", "p2_d": "Accès complet + Support prioritaire",
        "p3_t": "Forfait VIP", "p3_d": "Tout compris + Configuration mondiale",
        "btn_mp": "💳 PAYER MAINTENANT",
        "btn_wa": "💬 COMMANDER SUR WHATSAPP",
        "garantia": "🔒 Connexion sécurisée • Livraison mondiale instantanée"
    },
    "zh": {
        "nombre": "中文",
        "eslogan": "数字解决方案与即时全球访问",
        "sub": "选择您的套餐。快速激活，全天候专属支持。",
        "p1_t": "基础套餐", "p1_d": "快速访问 + 激活码",
        "p2_t": "专业套餐", "p2_d": "完整访问 + 优先支持",
        "p3_t": "VIP 旗舰套餐", "p3_d": "全包服务 + 全球配置",
        "btn_mp": "💳 立即支付",
        "btn_wa": "💬 WHATSAPP 咨询",
        "garantia": "🔒 安全连接 • 全球即时交付"
    }
}

class SharownGlobalHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        
        if "lang" in params and params["lang"][0] in IDIOMAS:
            lang = params["lang"][0]
        else:
            accept = self.headers.get("Accept-Language", "en").split(",")[0].split("-")[0].lower()
            lang = accept if accept in IDIOMAS else "en"

        t = IDIOMAS[lang]
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()

        html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{MARCA} | {t['eslogan']}</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{ background: radial-gradient(circle at top, #0f172a, #020617); color: #f8fafc; font-family: system-ui, -apple-system, sans-serif; margin: 0; padding: 20px 15px 40px; text-align: center; }}
  .topbar {{ display: flex; justify-content: center; gap: 8px; flex-wrap: wrap; margin-bottom: 20px; }}
  .lang-btn {{ background: #1e293b; color: #94a3b8; border: 1px solid #334155; padding: 6px 12px; border-radius: 20px; text-decoration: none; font-size: 13px; font-weight: 600; }}
  .lang-btn.active {{ background: #0284c7; color: #fff; border-color: #38bdf8; }}
  .brand {{ font-size: 14px; letter-spacing: 3px; color: #38bdf8; font-weight: 800; text-transform: uppercase; }}
  h1 {{ font-size: 28px; margin: 10px 0; color: #ffffff; }}
  .sub {{ color: #cbd5e1; font-size: 15px; max-width: 520px; margin: 0 auto 30px; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 18px; max-width: 960px; margin: auto; }}
  .card {{ background: rgba(30, 41, 59, 0.85); border: 1px solid #334155; border-radius: 18px; padding: 25px 20px; display: flex; flex-direction: column; justify-content: space-between; box-shadow: 0 12px 30px rgba(0,0,0,0.4); }}
  .card.featured {{ border: 2px solid #38bdf8; background: rgba(15, 23, 42, 0.95); }}
  .pkg-title {{ font-size: 20px; font-weight: 700; color: #f1f5f9; }}
  .pkg-desc {{ font-size: 14px; color: #94a3b8; margin: 8px 0 15px; }}
  .price {{ font-size: 34px; font-weight: 900; color: #22c55e; margin: 10px 0 20px; }}
  .price span {{ font-size: 14px; color: #94a3b8; font-weight: 600; }}
  .btn-mp {{ display: block; background: #009ee3; color: #fff; font-weight: 800; padding: 13px; border-radius: 10px; text-decoration: none; margin-bottom: 10px; }}
  .btn-wa {{ display: block; background: #22c55e; color: #052e16; font-weight: 800; padding: 13px; border-radius: 10px; text-decoration: none; }}
  .footer {{ margin-top: 35px; font-size: 13px; color: #64748b; }}
</style>
</head>
<body>
  <div class="topbar">
    <a class="lang-btn {'active' if lang=='es' else ''}" href="?lang=es">🇲🇽 Español</a>
    <a class="lang-btn {'active' if lang=='en' else ''}" href="?lang=en">🇺🇸 English</a>
    <a class="lang-btn {'active' if lang=='pt' else ''}" href="?lang=pt">🇧🇷 Português</a>
    <a class="lang-btn {'active' if lang=='fr' else ''}" href="?lang=fr">🇫🇷 Français</a>
    <a class="lang-btn {'active' if lang=='zh' else ''}" href="?lang=zh">🇨🇳 中文</a>
  </div>
  <div class="brand">⚡ {MARCA} ⚡</div>
  <h1>{t['eslogan']}</h1>
  <p class="sub">{t['sub']}</p>
  <div class="grid">
    <div class="card">
      <div>
        <div class="pkg-title">{t['p1_t']}</div>
        <div class="pkg-desc">{t['p1_d']}</div>
        <div class="price">$299 <span>MXN</span></div>
      </div>
      <div>
        <a class="btn-mp" href="{LINK_PAGO_299}">{t['btn_mp']}</a>
        <a class="btn-wa" href="https://wa.me{WHATSAPP}?text=Hola,%20me%20interesa%20el%20{t['p1_t']}%20($299)">{t['btn_wa']}</a>
      </div>
    </div>
    <div class="card featured">
      <div>
        <div class="pkg-title">⭐ {t['p2_t']}</div>
        <div class="pkg-desc">{t['p2_d']}</div>
        <div class="price">$599 <span>MXN</span></div>
      </div>
      <div>
        <a class="btn-mp" href="{LINK_PAGO_599}">{t['btn_mp']}</a>
        <a class="btn-wa" href="https://wa.me{WHATSAPP}?text=Hola,%20me%20interesa%20el%20{t['p2_t']}%20($599)">{t['btn_wa']}</a>
      </div>
    </div>
    <div class="card">
      <div>
        <div class="pkg-title">👑 {t['p3_t']}</div>
        <div class="pkg-desc">{t['p3_d']}</div>
        <div class="price">$799 <span>MXN</span></div>
      </div>
      <div>
        <a class="btn-mp" href="{LINK_PAGO_799}">{t['btn_mp']}</a>
        <a class="btn-wa" href="https://wa.me{WHATSAPP}?text=Hola,%20me%20interesa%20el%20{t['p3_t']}%20($799)">{t['btn_wa']}</a>
      </div>
    </div>
  </div>
  <div class="footer">{t['garantia']}</div>
</body>
</html>"""
        self.wfile.write(html.encode("utf-8"))
        hora = datetime.now().strftime("%H:%M:%S")
        print(f"[{hora}] 🌍 Visita en {MARCA} | Idioma activo: {t['nombre']} ({lang.upper()})")

    def log_message(self, format, *args):
        pass

print(f"\033[96m⚡ {MARCA} - SERVIDOR GLOBAL INICIADO EN PUERTO {PORT} ⚡\033[0m")
with socketserver.TCPServer(("", PORT), SharownGlobalHandler) as httpd:
    httpd.serve_forever()
