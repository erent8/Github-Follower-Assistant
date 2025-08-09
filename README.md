# GitHub Takipçi Analizi

Bu proje, GitHub kullanıcılarının **takip ettiği fakat kendisini takip etmeyen kullanıcıları** listeleyen basit bir Python uygulamasıdır.  
GitHub API kullanılarak senin takip ettiğin ve seni takip eden kullanıcılar çekilir, sonra karşılaştırılır.

---

## Özellikler

- Kendi GitHub kullanıcı adını ve API token’ını kullanarak takipçi/following verilerini çeker.
- Seni takip etmeyen kullanıcıları kolayca listeler.
- GitHub API pagination desteğiyle tüm kullanıcıları getirir.

---

## Gereksinimler

- Python 3.x  
- `requests` kütüphanesi (kurmak için: `pip install requests`)  
- GitHub Personal Access Token (API erişimi için)  

---

## Kullanım

1. GitHub’a github.com giriş yap.

2. Sağ üst köşede profil fotoğrafına tıkla, açılan menüden Settings’e git.

3. Sol menüde aşağı doğru kaydır, Developer settings seçeneğine tıkla.

4. Açılan sayfada yine sol menüden Personal access tokens bölümüne gir.

5. Burada iki seçenek göreceksin:
```python

Tokens (classic)

Fine-grained tokens
```

6. Yeni başlayanlar için Tokens (classic) yeterli ve daha kolaydır.

7. Generate new token butonuna tıkla, sonra Generate new token (classic) seç.

8. Token için bir isim (note) ver, örn: “My GitHub API Token”.

9. Token’ın erişim izinlerini seçmen gerekiyor.
Biz sadece kullanıcı bilgilerini çekeceğimiz için read:user ve user:follow izinlerini seçebilirsin. (Basit işlemler için genellikle herhangi bir izin seçmeden de çalışabilir ama bu iki izin güvenlidir.)

10. Token süresini belirle (örn. 30 gün, 60 gün veya No expiration).

11. En altta Generate token butonuna bas.

12. Oluşan token’ı hemen kopyala çünkü bu sayfa tekrar gösterilmiyor.

main.py dosyasını aç ve aşağıdaki değişkenleri kendi bilgilerinle güncelle:
```python
TOKEN = 'GITHUB_ACCESS_TOKEN'
USERNAME = 'kullanici_adi'
```

main.py çalıştır:
```python
python main.py
```
Örnek Çıktı
```python

Seni takip etmeyen kullanıcılar:
user1
user2
user3
```





