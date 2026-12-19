# Sohbet 3: Aşama 2 (Broadcast)

Bu aşamada echo sunucusunu, birden fazla kişinin aynı anda bağlanıp birbirinin mesajını gördüğü bir sohbet sunucusuna çevirdik.

**Aşamanın özeti:** giren listeye yazılır, mesaj gelince herkese dağıtılır, çıkan listeden silinir.

---

## Başlangıç noktası

Echo sunucusunda her bağlantı için `handler` (eski adıyla `echo`) fonksiyonu ayrı çalışır. Her fonksiyon yalnızca kendi `websocket` nesnesini bilir, diğer bağlantılardan haberi yoktur. Bu yüzden mesaj sadece gönderene geri dönüyordu. Bir mesajı herkese göndermek için tüm bağlantıları tutan **ortak bir yer** gerekiyordu.

---

## Adım 2.1: Bağlı istemcileri takip etmek

### Ne yaptık?
1. Dosyanın en üstüne, fonksiyonların dışına bir küme (set) ekledik:
   ```python
   connected = set()
   ```
2. Handler'ın başına, yeni gelen bağlantıyı kümeye ekleyen satırları koyduk:
   ```python
   connected.add(websocket)
   print(f"Yeni bağlantı. Toplam: {len(connected)}")
   ```

### Neden `connected` fonksiyonun dışında?
Fonksiyonun içinde tanımlansaydı her bağlantı kendi boş kümesini görürdü ve kimse kimseyi tanımazdı. Dışarıda tanımlı olduğu için sunucu çalıştığı sürece yaşar ve tüm bağlantılar **aynı listeyi** paylaşır.

### Neden `global connected` yazmadık?
Python'da fonksiyon içinde bir değişkene **yeni değer atarsan** (`connected = ...`) yerel bir değişken oluşur ve `global` gerekir. Biz yeniden atama yapmıyoruz, sadece mevcut nesnenin metodunu (`.add`) çağırıp onu değiştiriyoruz. Bu yüzden `global` gerekmez.

### Neden `list` değil `set`?
`list` de çalışırdı, yanlış bir seçim olmazdı. `set` seçmemizin sebepleri:
- **Anlam:** Bağlantılar bir sıra değil bir grup. Sıralarının önemi yok.
- **Tekrar yok:** Aynı bağlantı iki kez eklenemez. Listede yanlışlıkla iki kez eklenirse mesaj iki kez giderdi.
- **Hız:** Küme `add` ve `remove` işlemlerinde hızlıdır. Listede silmek, listeyi baştan taramak demektir. Birkaç sekmeyle fark hissedilmez ama alışkanlık olarak doğru olan bu.


### Test
`client.html` iki ayrı sekmede açıldı, sunucu terminalinde `Toplam: 1`, sonra `Toplam: 2` görüldü. Bu adımda henüz silme yoktu, kapanan sekme sayıyı düşürmüyordu. Bu bilerek öyleydi, 2.3'te çözüldü.

---

## Adım 2.2: Broadcast (herkese yayın)

### Ne yaptık?
Echo yapan satır:
```python
await websocket.send(message)
```
yerine, kümedeki herkese gönderen bir döngü koyduk:
```python
for client in connected:
    await client.send(message)
```
Gönderen de listede olduğu için kendi mesajını da görür. Sohbet uygulamalarında bu normaldir.

### Yeniden adlandırma
Artık echo yapmadığı için `echo` fonksiyonunun adını `handler` yaptık. İki yerde değişti: `async def handler(websocket):` ve `serve(handler, ...)`.

### Test
İki sekme açıldı, birinden yazılan mesaj ikisinde de göründü.

---

## Adım 2.3: Bağlantı kopunca temizlik

### Problem
Bir sekme kapanınca bağlantı `connected` içinde kalıyordu. Sayı düşmüyordu ve sunucu kapalı bağlantıya göndermeye çalışıyordu.

### Çözüm 1: `try / finally`
```python
connected.add(websocket)
try:
    async for message in websocket:
        ...
finally:
    connected.remove(websocket)
    print(f"Bağlantı koptu. Toplam: {len(connected)}")
```

**Nasıl çalışır?**
- `async for` döngüsü bağlantı boyunca döner ve gelen mesajları işler.
- Bağlantı bitince (normal kapanma ya da hata) döngü biter, yani `try` bloğu biter.
- `try` bloğu bitince `finally` her durumda çalışır ve bağlantıyı kümeden siler.

**Kim ne yapıyor?**
- `remove`: silme işini yapan satır.
- `finally`: o silmenin hata olsa bile atlanmamasını sağlayan yapı.

**`finally` olmasaydı ne olurdu?**
`remove`'u döngünün altına yazsaydık, normal kapanışlarda yine çalışırdı. Ama döngü **hata ile** biterse (ağ koptu, `send` hata verdi, kodda başka bir hata çıktı) Python bir sonraki satıra gitmez, hata yukarı fırlar ve döngünün altındaki `remove` hiç çalışmazdı. O bağlantı listede kalırdı. `finally` hata olsa da olmasa da çalışır.


### Çözüm 2: `list(connected)` ile kopya almak
```python
for client in list(connected):
    await client.send(message)
```
`await client.send(...)` satırında sunucu başka işlere geçebilir. O sırada başka bir bağlantı kapanıp `finally` ile kümeden eleman silerse, döngü yaptığımız küme değişmiş olur ve Python şu hatayı verir:
```
RuntimeError: Set changed size during iteration
```
`list(connected)` döngü için o anın kopyasını alır. Gerçek küme değişse de döngü bozulmaz.

Benzetme: Öğretmen yoklama alırken biri çıkıp listeden silinirse öğretmen yerini kaybeder. Çözüm, yoklamadan önce listenin fotokopisini almak.

**Önemli:** Kopya sadece döngü içindir. Asıl `connected` hâlâ bir `set`.

### Çözüm 3: Kapanmış bağlantıya gönderme hatasını yakalamak
Sonradan fark ettiğimiz açık: `list()` kopyası, o anda çıkan kişiyi de içerir. Kopya çekildikten sonra biri çıkarsa, kopyada hâlâ görünür ve ona `send` yapılır. Kapanmış bağlantıya gönderince `ConnectionClosed` hatası çıkar.

Bu hata mesajı **gönderen kişinin** handler'ında patlar. A mesaj yazar, B tam o sırada çıkmıştır, B'ye gönderme hatası A'nın `try` bloğundan çıkar, A'nın `finally`'sine gider ve A'nın bağlantısı da düşer. B yüzünden A atılmış olur.

Çözüm, her gönderimi kendi `try/except`'ine almak:
```python
for client in list(connected):
    try:
        await client.send(message)
    except ConnectionClosed:
        pass
```
- `pass`: "gönderemezsem sorun değil, sonrakine geç".
- Burada listeden silme yapmıyoruz. Silme işini zaten B'nin kendi handler'ındaki `finally` yapacak. Burada da silseydik `finally`'deki `remove` ikinci kez silmeye çalışıp `KeyError` verirdi.
- Hatayı kullanabilmek için dosyanın üstüne şunu ekledik:
  ```python
  from websockets.exceptions import ConnectionClosed
  ```

### İki `try` bloğu, iki ayrı iş

| Yapı | Konu | İş |
|---|---|---|
| Dış `try / finally` | Handler'ın sahibi (A) | A'nın bağlantısı nasıl biterse bitsin A'yı listeden sil |
| İç `try / except` | Mesajı alan kişi (B) | B'ye gönderemezsem sorun çıkarma, geç |

---

## Bağlantının açık mı kapalı mı olduğunu nasıl anlıyoruz?

Önceden kontrol etmiyoruz, işi yapınca hatadan öğreniyoruz:

1. **Kendi bağlantımız:** Sekme kapanınca tarayıcı bir kapanış mesajı yollar, kütüphane bunu görür ve `async for` döngüsü kendiliğinden biter.
2. **Başkasının bağlantısı:** `send` yaparız, kapalıysa `ConnectionClosed` hatası çıkar ve `except` ile yakalarız.

**Önceden kontrol neden işe yaramaz?** Kütüphanede `websocket.state` ile durum okunabilir. Ama "açık mı?" diye baktığın an ile `send` yaptığın an arasında bağlantı kapanabilir. Kontrol "açık" der, gönderirken yine hata çıkar. Bu yüzden `try/except` her durumda gerekli.

**`finally` ne zaman çalışır?** Bağlantı kapandığı anda değil, kapanışı kütüphane fark edip döngü bittikten sonra, kısa bir gecikmeyle çalışır. O birkaç milisaniyelik aralıkta bağlantı hâlâ listede durur. Çözüm 3'teki problem tam bu aralıktan çıkar.

**Ağ aniden giderse?** Kablo çekilir ya da Wi-Fi koparsa tarayıcı kapanış mesajı gönderemez. Kütüphane bunu kendi ping kontrolüyle fark edene kadar (varsayılan ayarlarla yarım dakika civarı) bağlantı listede kalır. Bu sürede gönderim denenirse `except` devreye girer. Aşama 6'da heartbeat (ping/pong) ile bunu kendimiz yöneteceğiz.

---

## Aşama sonu kodu (server.py)

```python
import asyncio
from websockets.asyncio.server import serve
from websockets.exceptions import ConnectionClosed

connected = set()


async def handler(websocket):
    connected.add(websocket)
    print(f"Yeni bağlantı. Toplam: {len(connected)}")
    try:
        async for message in websocket:
            print(f"Gelen: {message}")
            for client in list(connected):
                try:
                    await client.send(message)
                except ConnectionClosed:
                    pass
    finally:
        connected.remove(websocket)
        print(f"Bağlantı koptu. Toplam: {len(connected)}")


async def main():
    async with serve(handler, "localhost", 8765) as server:
        print("Sunucu çalışıyor: ws://localhost:8765")
        await server.serve_forever()


asyncio.run(main())
```

`client.html` bu aşamada değişmedi.

---

## Test listesi

1. Sunucuyu durdurup `py server.py` ile yeniden başlat (kod değişince sunucuyu yeniden başlatmak şart).
2. İki sekme aç, terminalde `Toplam: 1` sonra `Toplam: 2` görünmeli.
3. Birinden mesaj yaz, ikisinde de görünmeli.
4. Bir sekmeyi kapat, terminalde `Bağlantı koptu. Toplam: 1` yazmalı.
5. Kalan sekmeden mesaj gönder, hatasız geri gelmeli.
6. Yeni bir sekme aç, `Toplam: 2` olmalı (eskisi gibi 3 değil).

---

## Aklımda kalsın

- Kod değişince sunucuyu yeniden başlatmak şart.
- Bağlantılar ortak bir listeyi paylaşıyor ve `await` sırasında başka bağlantılar araya girip o listeyi değiştirebilir. `finally` ve `list(...)` bu yüzden var.
- `finally` hata olsa da olmasa da çalışır. Silme işini yapan şey `remove`, `finally` sadece onun atlanmamasını garanti eder.
- `list(...)` kopyası `Set changed size during iteration` hatasını önler. Kapanmış bağlantıya gönderme sorununu ise `try/except ConnectionClosed` çözer. İkisi ayrı problemler.
- Bir bağlantının kapalı olduğunu önceden değil, işi yaparken hatadan ya da döngünün bitmesinden anlıyoruz.
- Bir şey yanlış sonuç veriyorsa önce terminaldeki `Toplam` sayısına bak, çoğu sorun orada görünür.

## Sıradaki

Sohbet 5, Aşama 3: 3.1 JSON mesaj formatı, 3.2 takma adlar, 3.3 katıldı/ayrıldı mesajları, 3.4 temel arayüz.