# Sohbet 1: Kurulum

## Ne yaptık
Projenin çalışacağı ortamı hazırladık: Python, git, GitHub reposu, sanal ortam, websockets kütüphanesi ve yapay zekâ aracı için kural dosyası.

## Adım adım

### 0.1 Python sürümünü kontrol etmek
- Komut: `py --version`
- Windows'ta `python` komutu çalışmadı, `py` çalıştı. Bu bilgisayarda Python komutları `py` ile yazılır.
- Python bulunamayınca python.org'dan Python 3.13 kurduk. Kurulumda "Add python.exe to PATH" kutusunu işaretlemek önemli. PATH, terminalin programları nerede arayacağını bilmesini sağlar.
- Kurulumdan sonra açık PowerShell'i kapatıp yeniden açmak gerekir. Eski pencere yeni kurulumu görmez.

### 0.2 GitHub reposu ve clone
- GitHub'da `websocket-chat` adında public repo açtık (README ve Python .gitignore ile).
- `git clone <adres>` repoyu bilgisayara indirir. Clone, `git init` işini de kendisi yapar ve repoyu GitHub'a bağlar.
- `git clone` sonrası klasöre girmek için: `cd websocket-chat`
- Git kurulumu: git-scm.com'dan indirdik, kontrol komutu `git --version`.

### 0.3 Sanal ortam ve websockets
- `py -m venv venv`: `py` Python'u çalıştırır, `-m` bir modül çalıştırır, ilk `venv` modülün adı, ikinci `venv` oluşacak klasörün adı.
- `venv\Scripts\activate`: sanal ortamı açar. Satırın başında `(venv)` görünür. Terminali her kapatıp açtığında yeniden yazılır.
- `pip install websockets`: kütüphaneyi sanal ortamın içine kurar. Kurulan sürüm: 17.4.
- pip'in "yeni sürüm var" uyarısı zararsızdır, görmezden geldik.
- `venv` klasörü GitHub'a gitmez, çünkü `.gitignore` onu saklar.

### 0.4 PROGRESS.md ve AGENTS.md
- `PROGRESS.md`: projenin durumunu anlatan not dosyası. Yapay zekâ araçları projeyi buradan anlar. Her bölüm bitince güncellenir.
- `AGENTS.md`: Antigravity'nin her zaman okuduğu kural dosyası. Satır satır açıkla, küçük parçalarla ilerle, sadece istenen adımı yap gibi çalışma kurallarımız burada.

## Git'in üç kelimesi
- `git add`: değişen dosyayı gönderilecekler sepetine koyar.
- `git commit -m "not"`: sepettekileri bilgisayarda bir kayıt noktası olarak kaydeder.
- `git push`: kayıtları GitHub'a gönderir.
- `git status`: neyin değiştiğini ve durumu gösterir.

## Karşılaştığımız sorunlar
1. **"Python bulunamadı":** Python kurulu değildi. Kurduktan sonra `python` yine bulunamadı, `py` çalıştı.
2. **Commit'te isim ve e-posta istedi:** Git her kaydın altına imza atar. Bir kere ayarlanır:
   - `git config --global user.name "Ad Soyad"`
   - `git config --global user.email "adres"`
3. **E-posta gizliliği:** Repo public olduğu için e-posta adresi commit'lerde herkese görünür. GitHub Settings > Emails'te "Keep my email addresses private" işaretlenip verilen `noreply` adresi kullanıldı.
4. **Push'ta GitHub girişi:** Tarayıcıdan giriş yapıldı. "Authentication succeeded" sayfası çıkmasa da push gitti. Kontrol: `git status` içinde `up to date with 'origin/main'` yazması.

## Aklında kalsın
- Komutların ne yaptığını bil, sadece kopyalama.
- Hata alınca mesajı aynen kopyala, tahmin etme.
- Her bölüm bitince PROGRESS.md güncellenir ve GitHub'a gönderilir.