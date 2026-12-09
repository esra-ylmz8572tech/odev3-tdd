# Rapor Tabloları

- **Grup numarası:** 14
- **Public GitHub deposu:** https://github.com/esra-ylmz8572tech/odev3-tdd
- **Ortam:** Python 3.13.7, Django 5.2.19, pytest 8.4.2, pytest-django 4.14.0, Selenium 4.52.0
- **Son test komutu:** `python -m pytest -v` — 23 passed in 16.85s

Teslim edilen kod ve testler, GitHub'daki `main` dalıyla uyumludur.

## 1. Senaryolar, testler ve son durum

| Senaryo | Beklenen sonuç | Test adı / araç | Sonuç |
|---|---|---|---|
| S1 | Form ve `Öğrenci numarası giriniz.` mesajı görünür; sonuç kartı yoktur. | `test_s1_page_heading`, `test_s1_initial_page_form_message_and_no_result` / pytest-django; `test_s1_initial_page` / Selenium | Geçti (S1 aşamasında 3 passed; son toplu çalıştırmada 23 passed). |
| S2 | `20260001` için Ada Deniz ve numarası görünür. | `test_s2_find_student_returns_ada_deniz` / pytest; `test_s2_search_returns_ada_deniz` / pytest-django; `test_s2_search_ada_deniz_flow` / Selenium | Geçti (S2 aşamasında 6 passed; son toplu çalıştırmada 23 passed). |
| S3 | `20260002` için Ege Kaya görünür. | `test_s3_find_student_returns_ege_kaya` / pytest; `test_s3_search_returns_ege_kaya` / pytest-django | Geçti (S3 aşamasında 8 passed; son toplu çalıştırmada 23 passed). |
| S4 | `99999999` için `None`; bulunamadı mesajı, sonuç kartı yok. | `test_s4_find_student_unknown_number_returns_none` / pytest; `test_s4_search_unknown_number_shows_not_found` / pytest-django; `test_s4_search_unknown_number_flow` / Selenium | Geçti: 3 testin üçü de geçti (S4 aşamasında 14 passed; son toplu çalıştırmada 23 passed). |
| S5 | `2026` tam numarayla eşleşmez; `None`. | `test_s5_find_student_partial_number_returns_none` / pytest | Geçti. Test ilk çalıştırmada kod değiştirilmeden geçti (`find_student` zaten tam eşleşme yaptığı için); son toplu çalıştırmada 23 passed. |
| S6 | Boş sorgu için `None`; numara girme mesajı, sonuç kartı yok. | `test_s6_find_student_empty_string_returns_none` / pytest; `test_s6_empty_query_shows_prompt_and_no_result` / pytest-django | Geçti. Testler ilk çalıştırmada kod değiştirilmeden geçti (boş sorgu zaten `None` ve ilk mesajı döndürüyordu); son toplu çalıştırmada 23 passed. |
| S7 | Aynı tarayıcıda `20260001 → 20260002 → 99999999`; sonuç yenilenir, son adımda eski kart kalmaz. | `test_s7_consecutive_searches_update_result` / Selenium | Geçti. Ardışık aramalar ve sonuç kartının güncellenmesi başarıyla doğrulandı (son toplu çalıştırmada 23 passed). |
| S8 | Kaynak liste, kayıtlar ve sıra korunur; tekrar sorgu aynı sonucu verir. | `test_s8_search_does_not_modify_source_data`, `test_s8_search_does_not_change_student_order`, `test_s8_repeated_search_returns_same_result`, `test_s8_search_does_not_modify_data_after_multiple_queries` / pytest | Geçti. Dört S8 birim testi başarılı oldu (son toplu çalıştırmada 23 passed). |
| E1 — Boşluk temizleme | Dış boşluklar temizlenerek `" 20260001 "` için Ada Deniz bulunur; `"   "` gibi yalnız boşluk girilmesi boş sorgu sayılır (`None`, `Öğrenci numarası giriniz.`, sonuç kartı yok). | `test_e1_find_student_trims_outer_whitespace`, `test_e1_find_student_whitespace_only_returns_none` / pytest; `test_e1_search_trims_outer_whitespace`, `test_e1_whitespace_only_query_shows_prompt_and_no_result` / pytest-django | Geçti: 4 E1 testinin tamamı geçti (son toplu çalıştırmada 23 passed in 16.85s). |

## 2. RED–GREEN döngüleri

| Senaryo | RED commit bağlantısı ve başarısızlık nedeni | GREEN commit bağlantısı ve sonuç |
|---|---|---|
| S1 | [124012c](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/124012c) — Şablonda yalnızca `Başlangıç sayfası` metni bulunduğu için başlık, form alanları ve yönlendirme mesajı kontrolleri başarısız oldu (3 failed). | [7a14e44](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/7a14e44) — `search.html` içine başlık, arama formu ve yönlendirme mesajı eklendi; S1 görünüm ve Selenium testleri geçti (3 passed). |
| S2 | Birim: [45db49f](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/45db49f), Web/Tarayıcı: [d23e7fc](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/d23e7fc) — `find_student` fonksiyonu `NotImplementedError` fırlattı (1 failed); ardından view GET parametresini işlemediği için `Öğrenci bulundu.` mesajı ve sonuç kartı oluşmadı (2 failed, 4 passed). | Birim: [9a96694](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/9a96694), Web/Tarayıcı: [b81b13f](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/b81b13f) — `find_student`, `views.py` ve `search.html` güncellendi; `20260001` sorgusunda Ada Deniz döndü ve tüm testler geçti (6 passed). |
| S4 | [51f91c7](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/51f91c7) — `99999999` aranınca sayfada `Öğrenci bulunamadı.` mesajı yoktu; görünüm testi başarısız oldu. | [b4e66d1](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/b4e66d1) — `students/views.py` içine eşleşme yoksa bu mesaj eklendi; testler geçti. |
| S7 | Yerel RED commit: `04b27f5` — Ardışık arama testi eklendi. Test, bilinmeyen öğrenci numarası için beklenen `Öğrenci bulunamadı.` mesajı gösterilmediğinden başarısız oldu. | Yerel GREEN commit: `6756fef` — S2 ve S4 değişiklikleri `main` ile birleştirildikten sonra S7 testi başarılı oldu (1 passed). |

## 3. Üyeler, GitHub hesapları ve katkılar

| Ad soyad | Öğrenci numarası | GitHub kullanıcı adı | Somut katkı | Commit bağlantısı |
|---|---|---|---|---|
| Esra Yılmaz | 230229050 | esra-ylmz8572tech | Ortak GitHub deposunu kurup ilk proje kaydını yükledi; S1 (web, Selenium), S2 (birim, web, Selenium) ve S3 (birim, web) senaryolarının testlerini ve uygulama geliştirmelerini gerçekleştirdi; `search.html` arayüz düzenlemesini yaptı; E1 (boşluk temizleme) ek senaryosunu birim ve web düzeylerinde RED–GREEN adımlarıyla uyguladı ve PR incelemelerini yürüttü. | [124012c](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/124012c), [7a14e44](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/7a14e44), [45db49f](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/45db49f), [9a96694](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/9a96694), [d23e7fc](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/d23e7fc), [b81b13f](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/b81b13f), [7b483f4](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/7b483f4), [1179fc4](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/1179fc4), [PR #1](https://github.com/esra-ylmz8572tech/odev3-tdd/pull/1), [9f9c5b7](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/9f9c5b7), [b0249be](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/b0249be), [PR #4](https://github.com/esra-ylmz8572tech/odev3-tdd/pull/4) |
| Gülsüm Çakmak | 230229051 | Gulsumcakmakk | S4 (birim, web, Selenium), S5 (birim) ve S6 (birim, web) senaryolarının testlerini ve ilgili uygulama düzenlemelerini gerçekleştirdi. | [51f91c7](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/51f91c7), [b4e66d1](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/b4e66d1), [PR #2](https://github.com/esra-ylmz8572tech/odev3-tdd/pull/2) |
| Yaren Akçay | 230229045 | yarenakcay | S7 ve S8 senaryolarının testlerini geliştirdi. Ardışık arama akışını Selenium ile, veri bütünlüğünü ve tekrarlanan sorguları pytest ile test etti. Toplu test sonuçlarını raporladı ve raporun birleştirilmesine katkı sağladı. | [Commit efdbaf4](https://github.com/esra-ylmz8572tech/odev3-tdd/commit/efdbaf4), [PR #3](https://github.com/esra-ylmz8572tech/odev3-tdd/pull/3) |

Uygulama ekran görüntüsü, RED–GREEN karşılaştırması ve son toplu test çıktısı teslim paketindeki `rapor.pdf` dosyasında yer almaktadır.