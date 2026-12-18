# PROGRESS

## Proje
Çok odalı canlı sohbet uygulaması (WebSocket). Backend: Python (websockets kütüphanesi). Frontend: düz JavaScript.

## Ortam
- İşletim sistemi: Windows
- Python 3.13.17 (Windows'ta komut: py; venv açıkken python da çalışır)
- Sanal ortam: venv klasörü (açmak için: .\venv\Scripts\Activate.ps1)
- Kurulu kütüphane: websockets 17.4
- Editör: VS Code (terminal VS Code içinden açılıyor)
- Kurallar: AGENTS.md dosyasında

## Dosyalar
- server.py: echo server, ws://localhost:8765 adresinde dinler. Çalıştırmak için: python server.py
- client.html: tarayıcı test istemcisi (sunucuya bağlanır, mesaj gönderir, gelen mesajı listeler). Sunucu çalışırken tarayıcıda açılır.
- .github/workflows/ci.yml: GitHub Actions. main'e her push'ta ve her pull request'te Python 3.13 kurar, websockets'i yükler, server.py'yi py_compile ile kontrol eder.
- notes/: sohbet notları

## Tamamlanan adımlar
- Sohbet 1 (kurulum) bitti:
  - 0.1 Python sürümü kontrol edildi
  - 0.2 GitHub reposu açıldı ve bilgisayara indirildi
  - 0.3 Sanal ortam ve websockets kuruldu
  - 0.4 PROGRESS.md ve AGENTS.md eklendi
- Sohbet 2 (Aşama 1, echo server) bitti:
  - 1.1 Echo server yazıldı ve test istemcisiyle denendi
  - 1.2 Tarayıcıdan bağlanan test istemcisi (client.html) yazıldı
  - 1.3 İlk GitHub Actions workflow'u eklendi, yeşil tik alındı
  - 1.4 PROGRESS.md güncellendi

## Sıradaki adım
- Sohbet 3, Aşama 2: 2.1 bağlı istemcileri takip etmek, 2.2 mesajı herkese yayınlamak (broadcast), 2.3 bağlantı kopunca temizlik ve iki sekmeyle test