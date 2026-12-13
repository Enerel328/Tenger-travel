# =====================================================
# Тэнгэр Трайвэл: энгийн вэб сервер (Python)
# Ажиллуулах: терминалд  python3 server.py  гэж бичнэ.
# Нэмэлт сан суулгах шаардлагагүй.
# =====================================================

import html
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import admin
from config import BASE_DIR, supabase  # 1. .env-ээс тохиргоо уншина

PUBLIC_DIR = BASE_DIR / "public"
# Өөрийн компьютер дээр: http://localhost:3000
# Интернетийн сервер дээр: платформ PORT-ыг өөрөө өгнө, тэгээд гаднаас хандах боломжтой болгоно
PORT = int(os.environ.get("PORT", 3000))
# Сервер дээр гаднаас хандах ёстой тул "0.0.0.0" (бүх хаяг), өөрийн компьютер дээр зөвхөн localhost
HOST = "0.0.0.0" if "PORT" in os.environ else "127.0.0.1"


# 2. Supabase-ээс аяллын жагсаалт авах (түлхүүр зөвхөн сервер дээр үлдэнэ)
def get_trips():
    return supabase("GET", "trips?select=id,name,days,price,description&order=id")


# 3. Нэг аяллыг карт болгох
def trip_card(trip):
    price = f"{int(float(trip['price'])):,}".replace(",", " ")
    return f"""
          <article class="card trip-card">
            <div class="band"></div>
            <div class="body">
              <span class="pill">{int(trip['days'])} хоног</span>
              <h3>{html.escape(trip['name'])}</h3>
              <p class="desc">{html.escape(trip.get('description') or '')}</p>
              <div class="foot">
                <div class="price"><small>Үнэ</small><strong>{price}₮</strong></div>
                <a class="btn btn-primary" href="#contact">Захиалах</a>
              </div>
            </div>
          </article>"""


def render_home():
    try:
        trips = get_trips()
        cards = "".join(trip_card(t) for t in trips) or \
            '<p class="status">Одоогоор аялал бүртгэгдээгүй байна.</p>'
    except Exception as error:
        print("Supabase алдаа:", error)
        cards = '<p class="status">Аяллын мэдээллийг ачаалж чадсангүй. Түр хүлээгээд дахин оролдоно уу.</p>'
    page = (PUBLIC_DIR / "index.html").read_text(encoding="utf-8")
    return page.replace("{{TRIPS}}", cards)


# 4. Хүсэлт хүлээн авч хариулах.
# Зөвхөн public хавтасны файлуудыг үзүүлнэ (.env хэзээ ч гарахгүй).
class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PUBLIC_DIR), **kwargs)

    def send_html(self, text):
        body = text.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def list_directory(self, path):
        # Хавтасны доторх файлын жагсаалтыг гаднаас харуулахгүй
        self.send_error(404)
        return None

    @staticmethod
    def is_admin(path):
        return path == "/admin" or path.startswith("/admin/")

    def do_GET(self):
        path = self.path.split("?")[0]
        if self.is_admin(path):
            admin.handle(self, "GET")
        elif path in ("/", "/index.html"):
            self.send_html(render_home())
        else:
            super().do_GET()

    def do_POST(self):
        if self.is_admin(self.path.split("?")[0]):
            admin.handle(self, "POST")
            return
        self.send_error(404)


if __name__ == "__main__":
    print(f"Сайт ажиллаж байна: http://{HOST}:{PORT}  (зогсоох: Ctrl+C)", flush=True)
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
