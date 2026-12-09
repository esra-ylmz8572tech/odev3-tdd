# Ödev 3 — TDD ile Öğrenci Bilgi Sistemi Sorgulama Prototipi

Bu Django projesi, `/` adresinde öğrenci numarasıyla sorgulama yapılabilen bir öğrenci bilgi sistemi prototipidir. Uygulama veritabanı kullanmadan `student_data.py` içindeki dört kurgusal öğrenci kaydı üzerinden çalışır; Test Sürüşlü Geliştirme (TDD) yaklaşımıyla **S1–S8** temel senaryoları ve **E1 (Boşluk Temizleme)** ek senaryosu kapsamında geliştirilmiştir.

- **Grup Numarası:** 14
- **GitHub Deposu:** https://github.com/esra-ylmz8572tech/odev3-tdd
- **Grup Üyeleri:** Esra Yılmaz (230229050), Gülsüm Çakmak (230229051), Yaren Akçay (230229045)

---

## 1. Kurulum ve Çalıştırma

Önerilen Python sürümü **3.12+** (proje Python 3.13.7 ve Django 5.2.19 ortamında doğrulanmıştır). Tüm komutlar proje ana dizininde çalıştırılır.

1. Sanal ortamı oluşturun ve etkinleştirin:

   ```bash
   python -m venv .venv
   ```

   - **Windows (PowerShell):** `.\.venv\Scripts\Activate.ps1`
   - **Linux / macOS:** `source .venv/bin/activate`

2. Bağımlılıkları kurun ve proje sağlığını doğrulayın:

   ```bash
   python -m pip install -r requirements.txt
   python manage.py check
   ```

3. Geliştirme sunucusunu başlatın:

   ```bash
   python manage.py runserver 127.0.0.1:8000
   ```

   Uygulama tarayıcıda `http://127.0.0.1:8000/` adresinden açılır.

---

## 2. Proje Dosya Yapısı

| Dosya | Açıklama |
| --- | --- |
| `manage.py`, `obs_project/` | Django proje ayarları ve `/` URL yönlendirmesi |
| `student_data.py` | Sabit dört kurgusal öğrenci kaydı (`STUDENTS`) |
| `student_search.py` | Tam eşleşmeli, kaynak veriyi koruyan ve dış boşlukları temizleyen `find_student(students, student_no)` arama işlevi |
| `students/views.py` | `GET` `student_no` parametresini `.strip()` ile temizleyip arama sonucunu ve durum mesajını şablona aktaran görünüm |
| `students/templates/students/search.html` | Arama formu, yönlendirme/durum mesajı ve sonuç kartını içeren kullanıcı arayüzü |
| `tests/test_student_search.py` | Arama işlevine ait 11 birim testi (`S2–S6`, `S8`, `E1`) |
| `tests/test_views.py` | Django test istemcisiyle çalışan 8 görünüm (web) testi (`S1–S4`, `S6`, `E1`) |
| `tests/test_functional.py` | Selenium ile çalışan 4 tarayıcı testi (`S1`, `S2`, `S4`, `S7`) |
| `RAPOR_TABLOLARI.md` | Senaryo sonuçları, RED–GREEN döngüleri ve üye katkı tabloları |

Veritabanı, model, migration, kullanıcı girişi ve kalıcı kayıt kullanılmamıştır.

---

## 3. Uygulanan Senaryolar ve Test Kapsamı

Her senaryo, ödev şartnamesinde belirtilen test düzeylerinde doğrulanmıştır. Uygulama değişikliği gerektiren senaryolarda önce başarısız testler (**RED**), ardından bu testleri geçiren uygulama kodu (**GREEN**) ayrı commit'ler hâlinde kaydedilmiştir. Mevcut kodla doğrudan karşılanan `S5` ve `S6` senaryoları ise ilgili testlerle doğrulanmıştır.

| Senaryo | Girdi / Uygulanan Davranış | Test Düzeyleri |
| --- | --- | --- |
| **S1** | İlk açılışta `Öğrenci Sorgulama` başlığı, arama formu ve `Öğrenci numarası giriniz.` mesajı görünür; sonuç kartı bulunmaz. | Görünüm, tarayıcı |
| **S2** | `20260001` → Ada Deniz kaydı döner; `Öğrenci bulundu.` mesajı ve sonuç kartı gösterilir. | Birim, görünüm, tarayıcı |
| **S3** | `20260002` → Ege Kaya kaydı döner; sonuç ilk kayda sabitlenmez. | Birim, görünüm |
| **S4** | `99999999` → `None` döner; `Öğrenci bulunamadı.` mesajı görünür, sonuç kartı bulunmaz. | Birim, görünüm, tarayıcı |
| **S5** | `2026` → `None` döner; kısmi eşleşme kabul edilmez. | Birim |
| **S6** | Boş dize (`""`) → `None` döner; `Öğrenci numarası giriniz.` mesajı görünür, sonuç kartı bulunmaz. | Birim, görünüm |
| **S7** | Aynı tarayıcı oturumunda `20260001 → 20260002 → 99999999` ardışık sorgularında sonuç güncellenir; son sorguda önceki kart kaldırılır. | Tarayıcı |
| **S8** | Sorgular kaynak listeyi, kayıtları ve sıralamayı değiştirmez; tekrarlanan sorgular aynı sonucu verir. | Birim |
| **E1 (Ek Senaryo — Boşluk Temizleme)** | `" 20260001 "` gibi başında/sonunda boşluk bulunan geçerli numaralarda dış boşluklar temizlenerek Ada Deniz bulunur; `"   "` gibi yalnızca boşluk girildiğinde `None` döner ve `Öğrenci numarası giriniz.` mesajı gösterilir (sonuç kartı oluşmaz). | Birim, görünüm |

---

## 4. Ortak İşlev ve Arayüz Kuralları

- `find_student(students, student_no)`, kendisine verilen listedeki numarayı dış boşlukları temizledikten sonra tam olarak eşleştirir; bulursa kaydın kopyası olan sözlüğü (`dict(student)`), boş/yalnızca boşluk veya eşleşmeyen numarada `None` döndürür.
- Numara `str` türündedir (`02026004` gibi baştaki sıfırlar korunur) ve kaynak veri ile sıralama değiştirilmez.

| Web Öğesi | Değer |
| --- | --- |
| Adres / yöntem / sorgu | `/` / `GET` / `student_no` |
| Başlık | `Öğrenci Sorgulama` |
| Giriş | `id="student-no"`, `name="student_no"`, `type="text"` (`required` yok) |
| Düğme / mesaj | `id="search-button"` / `id="search-message"` |
| Sonuç kartı | `id="student-result"` |
| Karttaki numara / ad | `id="result-student-no"` / `id="result-full-name"` |

- **Durum mesajları (HTTP 200):**
  - İlk açılış, boş veya yalnızca boşluk sorgusu: `Öğrenci numarası giriniz.`
  - Eşleşme: `Öğrenci bulundu.`
  - Eşleşmeme: `Öğrenci bulunamadı.`
- İlk açılış, boş ve bilinmeyen sorgularda `id="student-result"` öğesi DOM'da oluşturulmaz.

---

## 5. Testlerin Çalıştırılması

Sanal ortamın etkin olduğu terminalde aşağıdaki komutlar kullanılır:

- **Tarayıcısız hızlı kontrol (birim + görünüm testleri — 19 test):**

  ```bash
  python -m pytest -m "not browser" -v
  ```

- **Tüm testler (birim + görünüm + Selenium — 23 test):**
  Selenium testleri için Chrome/Chromium gerekir ve geliştirme sunucusu ayrı bir terminalde çalışıyor olmalıdır (`pytest` sunucuyu kendisi başlatmaz).

  **Terminal 1 — Django sunucusu:**

  ```bash
  python manage.py runserver 127.0.0.1:8000
  ```

  **Terminal 2 — Tüm test paketi:**

  ```bash
  python -m pytest -v
  ```

  Tarayıcı penceresini görünür şekilde izlemek için `HEADLESS=0` ortam değişkeni kullanılabilir. Tüm senaryolar tamamlandığında beklenen çıktı **23 passed** şeklindedir.

---

## 6. GitHub ve Teslim Notları

- Tüm geliştirmeler ilgili senaryo kodları ve `RED` / `GREEN` etiketleriyle ayrı dallarda yapılmış, Pull Request incelemeleri sonrasında `main` dalında birleştirilmiştir.
- Ayrıntılı test sonuçları, RED–GREEN commit bağlantıları, ekran görüntüleri ve grup üyelerinin katkıları teslim paketindeki **`rapor.pdf`** dosyasında yer almaktadır.
- Teslim ZIP paketine (`14.zip`) `.venv`, `__pycache__`, `.pytest_cache` ve tarayıcı sürücüsü ikilileri dahil edilmemiştir.