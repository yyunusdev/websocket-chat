# Sohbet 2: Aşama 1, Echo Server

Bu sohbette projenin ilk çalışan parçasını yazdık: bir WebSocket echo server, tarayıcıdan bağlanan bir test istemcisi ve ilk GitHub Actions workflow'u.

## Yapılanlar

- **1.1** `server.py`: Echo server yazıldı, `python -m websockets ws://localhost:8765` ile test edildi.
- **1.2** `client.html`: Tarayıcıdan bağlanan, mesaj gönderen ve gelen mesajı listeleyen test istemcisi.
- **1.3** `.github/workflows/ci.yml`: Her push'ta çalışan ilk Actions workflow'u, yeşil tik alındı.
- **1.4** `PROGRESS.md` güncellendi.

## Temel kavramlar

### Echo server nedir?
HTTP'de istek gelir, cevap verilir, bağlantı kapanır. WebSocket'te bağlantı bir kez kurulur ve açık kalır, iki taraf da istediği zaman mesaj yollayabilir. Echo server, gelen mesajı aynen geri yollayan en basit örnektir.

### async / await
- `async def`: İçinde beklemeler olabilecek fonksiyon (coroutine).
- `await`: "Bunu bekle, ama beklerken başka işlere bak" demek. Sadece `async def` içinde kullanılır.
- `asyncio.run(main())`: Event loop'u başlatan satır. Garsonları yöneten müdür gibi düşünülebilir.
- C#'taki `async Task` / `await` ile aynı mantık.

### server.py akışı
1. `asyncio.run(main())` event loop'u başlatır.
2. `main` sunucuyu **bir kez** açar ve `serve_forever()` ile bekler.
3. Biri bağlanınca sunucu yeniden başlamaz, o kişi için `echo(websocket)` çalışır. İki kişi bağlanırsa iki ayrı `echo` aynı anda çalışır.
4. `async for message in websocket` o kişinin mesajını bekler, gelince yazdırır ve geri yollar.
5. Kişi bağlantıyı kapatınca o kişinin `echo`'su biter, sunucu çalışmaya devam eder.

```python
async def echo(websocket):
    async for message in websocket:
        print(f"Gelen: {message}")
        await websocket.send(message)
```

### Test komutu
`python -m websockets ws://localhost:8765`
- `-m websockets`: Kütüphanenin içindeki hazır test istemcisini çalıştırır.
- `ws://`: WebSocket protokolü (HTTP'deki `http://` gibi).
- `localhost:8765`: Sunucudaki adres ve port ile aynı olmak zorunda.

### client.html (tarayıcı tarafı)
- **HTML**: Sayfada ne var (kutu, buton, liste). `id` özelliği, JavaScript'in elemanı bulması için verilen isimdir.
- **`new WebSocket("ws://localhost:8765")`**: Sunucuya bağlanır.
- **`ws.onopen`**: Bağlantı kurulunca çalışır.
- **`ws.onmessage`**: Sunucudan mesaj gelince çalışır, mesaj `olay.data` içindedir.
- **`ws.send(...)`**: Mesaj gönderir.
- JavaScript'te "bir şey olunca şu fonksiyonu çalıştır" yapısı, Python'daki `async for` ile aynı fikirdir: bekle ama programı kilitleme.

### GitHub Actions (ci.yml)
- `on: push / pull_request`: Workflow ne zaman çalışır.
- `runs-on: ubuntu-latest`: Her seferinde sıfırdan temiz bir Ubuntu makinesi açılır. Bilgisayardaki Python ve venv orada yok, her şeyi workflow kurar.
- `uses`: Hazır adım çağırır (`checkout`, `setup-python`). `run`: Terminal komutu çalıştırır.
- `python -m py_compile server.py`: Sunucuyu çalıştırmadan yazım hatası kontrolü yapar.
- Yeşil tik = tüm adımlar hatasız bitti. Kırmızı çarpı = bir adım hata verdi.
- İleride testler ve Docker build'i bu dosyaya eklenecek.

## Yaşanan sorun: iç içe repo

`git add .` sırasında "adding embedded git repository: websocket-chat" uyarısı geldi. Repo klasörünün içinde yanlışlıkla bir kez daha `websocket-chat` klonlanmıştı.

- `git restore --staged websocket-chat` ile sahneden geri alındı.
- `git -C websocket-chat status --short` boş çıktı, yani iç klasör sadece kopyaydı.
- `Remove-Item -Recurse -Force websocket-chat` ile silindi.
- Ders: `git clone` yapmadan önce `pwd` ile nerede olduğuna bak.

## Günlük rutin

**Açarken:**
```powershell
cd ~\Documents\websocket-chat
git pull
.\venv\Scripts\Activate.ps1
git status
```

**Kapatırken:**
```powershell
# Çalışan sunucuyu Ctrl+C ile durdur, dosyaları kaydet
git status
git add <dosyalar>
git commit -m "ne yaptığını kısaca yaz"
git push
```

- `(venv)` satır başında görünüyorsa sanal ortam açıktır. Her yeni terminalde tekrar etkinleştirilir.
- `git pull`: GitHub'daki son hali bilgisayara çeker.
- `git push`: Bilgisayardaki commit'leri GitHub'a gönderir.

## Sıradaki adım

Sohbet 3, Aşama 2: 2.1 bağlı istemcileri takip etmek, 2.2 mesajı herkese yayınlamak (broadcast), 2.3 bağlantı kopunca temizlik ve iki sekmeyle test.
