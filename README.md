# Тэнгэр Трайвэл вэб сайт

Аяллын жагсаалт (Supabase), админ хэсэгтэй вэб сайт.
Зөвхөн Python-ий стандарт сан ашигладаг: нэмэлт сан суулгах шаардлагагүй.

## Өөрийн компьютер дээр ажиллуулах

1. `.env.example` файлыг хуулж `.env` гэж нэрлээд утгуудаа бөглөнө.
2. Терминалд: `python3 server.py`
3. Хөтчөөр: http://localhost:3000 (админ: http://localhost:3000/admin)

## Интернетэд байршуулах (deploy)

- Build Command: `pip install -r requirements.txt`
- Start Command: `python server.py` (`Procfile` дотор ч бий)
- Сервер `PORT` хувьсагчийг автоматаар уншиж, бүх хаягаас (0.0.0.0) хүсэлт хүлээж авна.
- `.env` файл GitHub руу ордоггүй. Тиймээс платформын **Environment variables** хэсэгт дараах 3 утгыг нэмнэ:
  - `SUPABASE_URL`
  - `SUPABASE_ANON_KEY`: `sb_publishable_...` түлхүүр
  - `SUPABASE_SECRET_KEY`: `sb_secret_...` түлхүүр

## Анх удаа тохируулах

1. Supabase → SQL Editor дээр `supabase_trips.sql`, `supabase_admins.sql` файлуудыг ажиллуулна.
2. Админ нэмэх: `python3 create_admin.py`
