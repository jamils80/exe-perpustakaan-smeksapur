import io
import requests
from PIL import Image, ImageDraw

# 1. Buat kanvas 256x256 latar hijau zamrud (#065F46)
size = 256
img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

# Kotak dasar membulat hijau perpustakaan
draw.rounded_rectangle([12, 12, 244, 244], radius=44, fill="#065F46")

# 4 Sudut bingkai pemindai QR hijau mint terang (#6EE7B7)
w_b, l_b = 7, 28
# Kiri atas
draw.rectangle([42, 46, 42 + l_b, 46 + w_b], fill="#6EE7B7")
draw.rectangle([42, 46, 42 + w_b, 46 + l_b], fill="#6EE7B7")
# Kanan atas
draw.rectangle([214 - l_b, 46, 214, 46 + w_b], fill="#6EE7B7")
draw.rectangle([214 - w_b, 46, 214, 46 + l_b], fill="#6EE7B7")
# Kiri bawah
draw.rectangle([42, 204 - w_b, 42 + l_b, 204], fill="#6EE7B7")
draw.rectangle([42, 204 - l_b, 42 + w_b, 204], fill="#6EE7B7")
# Kanan bawah
draw.rectangle([214 - l_b, 204 - w_b, 214, 204], fill="#6EE7B7")
draw.rectangle([214 - w_b, 204 - l_b, 214, 204], fill="#6EE7B7")

# Sampul luar buku oranye-emas (#F59E0B)
draw.rounded_rectangle([54, 114, 202, 194], radius=10, fill="#F59E0B")

# Halaman kiri & kanan buku terbuka berwarna putih
draw.rounded_rectangle([62, 106, 126, 184], radius=6, fill="#FFFFFF")
draw.rounded_rectangle([130, 106, 194, 184], radius=6, fill="#F8FAFC")

# Garis-garis teks pada halaman buku
for y in (124, 138, 152, 166):
    draw.rectangle([74, y, 114, y + 4], fill="#94A3B8")
    draw.rectangle([142, y, 182, y + 4], fill="#94A3B8")

# 2. Unduh Logo SMKN 1 Purwoasri dari Google Drive & tempel di atas buku terbuka
url = "https://drive.google.com/uc?export=download&id=1KZZymSyz_c9hLLoV2Rcx5_VrabMre6Db"
resp = requests.get(url, timeout=30)
logo = Image.open(io.BytesIO(resp.content)).convert("RGBA")
logo = logo.resize((62, 62), Image.Resampling.LANCZOS)
img.paste(logo, (97, 46), logo)

# 3. Simpan sebagai file ikon Windows (.ico) multi-ukuran
img.save("icon.ico", format="ICO", sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])
print("icon.ico Perpustakaan berhasil dibuat!")
