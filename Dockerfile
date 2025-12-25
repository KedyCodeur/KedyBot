# Python 3.13 kullanıyoruz
FROM python:3.13-slim

# Çalışma dizini
WORKDIR /app

# ffmpeg yükle (müzik için gerekli)
RUN apt-get update && apt-get install -y ffmpeg

# Python kütüphanelerini yükle
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Proje dosyalarını kopyala
COPY . .

# Botu başlat
CMD ["python", "main.py"]
