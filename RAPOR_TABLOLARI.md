# Rapor Tabloları

Köşeli parantezli alanlar gerçek çalışma sonuçları ve GitHub bağlantılarıyla
doldurulmalıdır. Aşağıdaki örnek satırlar yapılmış bir çalışmayı temsil etmez.

Grup numarası: 14 

Public GitHub deposu: https://github.com/esra-ylmz8572tech/odev3-tdd 

Ortam: Python 3.13.7, Django 5.2.19, pytest 8.4.2, pytest-django 4.14.0, Selenium 4.52.0  

Son test komutu: `python -m pytest -v` — 23 passed in 15.27s

Teslim edilen kod ve testler, GitHub'daki projeyle uyumlu olmalıdır.

## 1. Senaryolar, testler ve son durum

S1 ve E1 satırları örnek yazım içerir. Aynı senaryoyu doğrulayan birden fazla test
aynı satırda gösterilebilir. S1 satırında grubun eklediği testler belirtilir.

| Senaryo | Beklenen sonuç | Test adı / araç | Sonuç |
|---|---|---|---|
| S1 — örnek yazım | Form ve `Öğrenci numarası giriniz.` mesajı görünür; sonuç kartı yoktur. | [Kendi S1 görünüm testiniz] / pytest-django; [kendi S1 tarayıcı testiniz] / Selenium | [Son çalıştırmadaki gerçek sonuç; çalıştırmadan “geçti” yazmayınız.] |
| S2 | `20260001` için Ada Deniz ve numarası görünür. | [Birim, görünüm, tarayıcı test adları] | [Gerçek sonuç] |
| S3 | `20260002` için Ege Kaya görünür. | [Birim ve görünüm test adları] | [Gerçek sonuç] |
| S4 | `99999999` için `None`; bulunamadı mesajı, sonuç kartı yok. | [Birim, görünüm, tarayıcı test adları] | [Gerçek sonuç] |
| S5 | `2026` tam numarayla eşleşmez; `None`. | [Birim test adı] | [Gerçek sonuç] |
| S6 | Boş sorgu için `None`; numara girme mesajı, sonuç kartı yok. | [Birim ve görünüm test adları] | [Gerçek sonuç] |
| S7 | Aynı tarayıcıda `20260001 → 20260002 → 99999999`; sonuç yenilenir, son adımda eski kart kalmaz. |  `test_s7_consecutive_searches_update_result` (Selenium) | Geçti. Ardışık aramalar ve sonuç kartının güncellenmesi başarıyla test edildi. |
| S8 | Kaynak liste, kayıtlar ve sıra korunur; tekrar sorgu aynı sonucu verir. | `test_s8_search_does_not_modify_source_data`, `test_s8_search_does_not_change_student_order`, `test_s8_repeated_search_returns_same_result`, `test_s8_search_does_not_modify_data_after_multiple_queries` (pytest) | Geçti. Dört S8 birim testi başarılı oldu. |
| E1 — yalnız örnek seçim | Dış boşluklar temizlenirse ` 20260001 ` için Ada Deniz bulunur; yalnız boşluk girilmesi boş sorgu sayılır. [Kendi seçiminizle değiştiriniz.] | [Seçtiğiniz davranışı sınayan gerçek test adları / araçları] | [Son çalıştırmadaki gerçek sonuç] |

## 2. İki RED–GREEN döngüsü

Grubun gerçekleştirdiği iki döngü için ilgili GitHub commit bağlantıları ve
sonuçlar yazılır. S1 ve S2 aşağıda yalnız örnek olarak kullanılmıştır.

| Senaryo | RED commit bağlantısı ve başarısızlık nedeni | GREEN commit bağlantısı ve sonuç |
|---|---|---|
| S1 — örnek | [Gerçek bağlantı] — [Eklenen testte gözlenen eksik davranış] | [Gerçek bağlantı] — [Testi geçiren değişiklik ve sonuç] |
| S2 — örnek | [Gerçek bağlantı] — [Beklenen kaydın neden bulunamadığı] | [Gerçek bağlantı] — [Doğru kaydı döndüren değişiklik ve sonuç] |
| S7         | Yerel RED commit: `04b27f5` – Ardışık arama testi eklendi. Test, bilinmeyen öğrenci numarası için beklenen "Öğrenci bulunamadı." mesajı gösterilmediğinden başarısız oldu. | Yerel GREEN commit: `6756fef` – S2 ve S4 değişiklikleri main ile birleştirildikten sonra S7 testi başarılı oldu (1 passed). |

## 3. Üyeler, GitHub hesapları ve katkılar

Grubun 4–5 üyesinin tamamı tabloda yer almalıdır. Somut katkı test, uygulama veya
kod incelemesiyle ilişkilendirilir. Eşli çalışmada üyelerin rolleri açıklanır.

| Ad soyad | Öğrenci numarası | GitHub kullanıcı adı | Somut katkı | Commit bağlantısı |
|---|---|---|---|---|
| Yaren Akçay | 230229045 | yarenakcay | S7 ve S8 senaryolarının testlerini geliştirdi. Ardışık arama akışını Selenium ile, veri bütünlüğünü ve tekrarlanan sorguları pytest ile test etti. Toplu test sonuçlarını raporladı ve raporun birleştirilmesine katkı sağladı. | [Commit efdbaf4](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/efdbaf4), [PR #3](https://github.com/esra-ylmz8572tech/odev3-tdd/pull/3) |
| Gülsüm Çakmak | 230229051 | Gulsumcakmakk | S4, S5 ve S6 senaryolarının testlerini ve ilgili uygulama düzenlemelerini gerçekleştirdi. | [PR #2](https://github.com/esra-ylmz8572tech/odev3-tdd/pull/2) |
| Esra Yılmaz | 230229050 | esra-ylmz8572tech | S1, S2 ve S3 senaryolarının testlerini ve uygulama geliştirmelerini gerçekleştirdi. GitHub deposunu oluşturdu ve ilk commit'i yaptı. | [PR #1](https://github.com/esra-ylmz8572tech/odev3-tdd/pull/1) |

Tablolar bir uygulama görüntüsü, bir RED–GREEN karşılaştırması ve son toplu test
çıktısıyla desteklenir. Her test için ayrı ekran görüntüsü gerekmez.
