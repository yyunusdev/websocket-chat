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
- server.py: broadcast sunucusu, ws://localhost:8765 adresinde dinler. Bağlı istemcileri global `connected` kümesinde tutar. Bir istemciden gelen mesajı bağlı herkese gönderir. Bağlantı kopunca try/finally ile kümeden çıkarır. Yayın döngüsü `list(connected)` kopyası üzerinde döner. Çalıştırmak için: python server.py (kod değişince sunucuyu yeniden başlat)
- client.html: tarayıcı test istemcisi (sunucuya bağlanır, mesaj gönderir, gelen mesajı listeler). Sunucu çalışırken tarayıcıda açılır. Birden fazla sekmede açılarak yayın test edilir.
- .github/workflows/ci.yml: GitHub Actions. main'e her push'ta ve her pull request'te Python 3.13 kurar, websockets'i yükler, server.py'yi py_compile ile kontrol eder.
- notes/: sohbet notları (sohbet-2.md, sohbet-3.md)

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
- Sohbet 3 (Aşama 2, broadcast) bitti:
  - 2.1 Bağlı istemciler global `connected` kümesinde takip edilmeye başlandı
  - 2.2 Gelen mesaj bağlı herkese yayınlanıyor, echo fonksiyonu handler olarak yeniden adlandırıldı
  - 2.3 Bağlantı kopunca try/finally ile listeden çıkarılıyor, yayın döngüsü list() kopyası üzerinde dönüyor. İki sekmeyle test edildi

## Sıradaki adım
- Sohbet 5, Aşama 3: 3.1 JSON mesaj formatı, 3.2 takma adlar (nickname), 3.3 katıldı/ayrıldı mesajları, 3.4 temel arayüz