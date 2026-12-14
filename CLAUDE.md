# Durum Notu (2026-12-14)

## Bu oturumda yapılanlar
- `/gpa` sayfasında geri tuşu bug'ı düzeltildi: ders arama kutusundaki `autocomplete="off"`
  (`templates/gpa.html`) tarayıcıların bfcache geri-dönüşünde o alanı temizlemesine sebep
  oluyordu, harf notu `<select>`'i etkilenmiyordu. Kaldırıldı.
- Hesap/login sistemi **kurulmadı** (kullanıcıyla konuşuldu, şifre/DB yönetiminin külfeti
  nedeniyle vazgeçildi — ayrıca Render'ın ücretsiz planında disk kalıcı değil). Bunun yerine
  `/gpa` sayfasına **localStorage tabanlı "kayıtlı derslerim"** özelliği eklendi: hesaplanan
  ders+harf notu listesi tarayıcıda saklanıyor, sayfa açılışında "Yükle/Temizle" seçeneği
  sunuluyor. Adım 2'ye satır bazlı ekle/çıkar butonları da eklendi (`satirSil`, `dersEkle`).
  Hiçbir backend/DB değişikliği yok — tamamen `templates/gpa.html` içinde client-side.
  Commit: `dc530dc` (push edildi).
- 2026-10-24'te yapılıp commit edilmemiş duran işler (102 serisi 5 yeni ders + 101 serisi
  syllabus güncellemesi, aşağıdaki iki bölüm) bu oturumda commit'lendi ve push edildi:
  commit `ed74521`. `syllabuslar/` klasörü de kullanıcı onayıyla repoya dahil edildi (gitignore
  yapılmadı — kullanıcı "evet, dahil et" dedi).

## Açık / devam edecek işler (güncel)
- **MATH101 ve NS101** hâlâ güncel 2026-2027 güz syllabus'una göre teyit edilmedi (aşağıdaki
  "101 derslerinin syllabus güncellemesi" bölümüne bak — 4/6 tamamlandı, bu ikisi bekliyor).
  Kullanıcı güncel syllabusları yükleyince `syllabuslar/`'a eklenecek, karşılaştırılıp güncellenecek.
- 102 serisi dışında başka ders eklenecek mi belli değil, kullanıcıya sorulmadı.
- GPA sayfasındaki yeni ekle/çıkar + localStorage özelliği gerçek tarayıcıda manuel test
  edilmedi (Chrome eklentisi bu oturumda bağlı değildi) — jsdom ile uçtan uca mantık testi
  yapıldı ve geçti, ama kullanıcının bir ara tarayıcıda deneyip onaylaması iyi olur.

---

# Eski Durum Notu (2026-10-24, aşağıdaki bölümler artık commit'lenmiş durumda)

## Son yapılanlar
- Ders bazlı hesaplamaya 5 yeni ders eklendi: **MATH102, HIST192, SPS102, TLL102, NS102**.
  Artık toplam 10 ders destekleniyor: SPS101, HIST191, IF100, TLL101, NS101, MATH101, SPS102, HIST192, TLL102, MATH102, NS102.
- Her yeni ders için: `app.py`'de `/syllabus` dispatch + `/hesapla-<ders>` route'u, `templates/<ders>.html` formu,
  gerekiyorsa `harf_notu_hesapla()`'ya yeni `elif` dalı, `templates/ders_sec.html` dropdown'ına seçenek,
  `templates/index.html`'deki "Desteklenen Dersler" rozetlerine (Sabancı ders kataloğuna external link, aynı format) ekleme yapıldı.
- `MATH101` formuna (`templates/math101.html`) input `min`/`max` eklendi — kullanıcı daha önce alanın gerçek üst sınırından büyük bir değer (200) girip kafası karışmıştı, artık tarayıcı anında uyarıyor.
- `app.py`'ye `yari_yukari_yuvarla()` helper'ı eklendi (NS102'nin "ondalık .5+ ise yukarı yuvarla" kuralı için, `decimal.ROUND_HALF_UP` kullanıyor).
- `templates/sonuc.html`'e genel amaçlı `uyari_metni` bloğu eklendi (NS102'nin "sınav ortalaması <30 ise otomatik F" uyarısı için; başka derslerde de kullanılabilir).
- Syllabus dosyaları `syllabuslar/` klasöründe duruyor (gitignore'da değil, commit edilmedi — muhtemelen commit'e dahil edilmemeli, kullanıcıyla teyit edilmeli).

## Her dersin kısa özeti (yüzde dağılımı, kaynak: syllabuslar/)
- **MATH102**: MT1 27% (54 üzerinden girilir), MT2 27% (54), Final 40% (80), Recitation 6% (8 üzerinden), Lecture Attendance 5% (5 üzerinden, direkt puan). Bonus yok. Max toplam = 105 (syllabus'taki yüzdeler zaten 105'e toplanıyor). Harf notu yok (çizgi dersi, cizgi_notu=True).
- **HIST192**: Ara Sınav 40%, Final 40%, Quiz1+Quiz2 (10'ar), Bonus (Gezi İzlenim Videosu, 5). Toplam 100'e sabitleniyor (`min(...,100)`). Harf notu tablosu HIST191 ile birebir aynı (89.45 A, ...).
- **SPS102**: MT1/MT2 25%'er (100 üzerinden, /4), Research Proposal Video 10, Research Paper 20, 5 Discussion Session 4'er, bonus: 2 Quiz 3'er + IC Workshop 4. Toplam sabitlenmiyor, bonuslarla 110'a kadar çıkabilir (SPS101 ile aynı mantık). Harf notu: generic fallback tablo (90 A, 86 A- ...).
- **TLL102**: Katılım 25, Ara Sınav 20, Final 30, 6 kısa quiz 3'er (en iyi 5'i sayılır=15), 2 uzun quiz 5'er (10), bonus +3. Toplam 100'e sabitleniyor. Harf notu: generic fallback tablo.
- **NS102**: Exam (Midterm+Final ortalaması) %70, Virtual Lecture %10 (14 hafta, en düşük 3 silinir), Homework %5 (14 hafta, en düşük 3 silinir), Active Lecture %5 (tek kümülatif yüzde girdisi, >80 ise max), Recitation %10 (tek kümülatif yüzde girdisi, >80 ise max). Sonuç `yari_yukari_yuvarla()` ile tam sayıya yuvarlanıyor (.5+ yukarı). Harf notu tablosu var (90 A, 85 A-, ... 45 D, altı F). **Sınav ortalaması <30 ise otomatik F** (syllabus kuralı, `uyari_metni` ile kullanıcıya gösteriliyor).
  - Varsayım (teyit edilmedi): Active Lecture bölümündeki syllabus metninde ">80% = 10 puan" yazıyordu ama bu muhtemelen Recitation bölümünden kopyala-yapıştır hatası; tablodaki gerçek ağırlık (%5) baz alındı, max 5 puan olarak hesaplandı.

## Açık / devam edecek işler (2026-10-24'teki hal — güncel durum için en üstteki bölüme bak)
- ~~Henüz commit atılmadı~~ → 2026-12-14'te commit'lendi ve push edildi (`ed74521`).
- Başka ders eklenecek mi (102 serisi dışında) belli değil, kullanıcıya sorulmalı.
- ~~`syllabuslar/` klasörünün repoya dahil edilip edilmeyeceği netleşmedi~~ → kullanıcı
  2026-12-14'te "dahil et" dedi, commit'lendi.

## 101 derslerinin syllabus güncellemesi (2026-10-24, aynı gün devamı)
102 serisi 2026-2027 güz syllabuslarıyla eklenmişti ama orijinal 101 dersleri (SPS101, HIST191, IF100,
TLL101, MATH101, NS101) hâlâ eski 2025-2026 bahar syllabuslarına göre kodlanmıştı. Kullanıcı güncel
2026-2027 güz syllabuslarını `syllabuslar/` klasörüne tek tek yüklüyor; her biri gelince `app.py`'deki
ilgili `hesapla-<ders>` route'u ve `templates/<ders>.html` formuyla karşılaştırılıp gerekirse güncelleniyor.

**Tamamlananlar (4/6):**
- **SPS101** — değişti: Discussion session sayısı 6'dan 5'e düştü, "en düşüğü düş" kuralı kalktı (artık
  5 session'ın hepsi sayılıyor, her biri 4 puan). `gs` (Guided Summary) ve `rp` alanına üst sınır (15) eklendi,
  `rp` etiketi "Research Paper"dan "Synthesis Paper"a çevrildi (syllabus'taki gerçek isim). Bonus alanlarına
  (bonus_q1/bonus_q2=3, bonus_ic=2) üst sınır eklendi. Midterm ağırlıkları (25%+25%) ve harf notu tablosu
  (generic fallback) değişmedi.
- **HIST191** — hesaplama mantığında hiçbir fark yok (Ara Sınav %40, Final %40, 2 Quiz 10'ar=%20, Bonus
  "Gezi İzlenim Videosu" %5, harf notu tablosu 89.45 A... HIST192 ile birebir aynı). Sadece kozmetik: form
  etiketi "Bonus Proje"den "Bonus Ödevi - Gezi İzlenim Videosu"ya düzeltildi, tüm input'lara min/max eklendi.
- **IF100** — büyük değişiklik: ağırlıklar 45/45/10'dan **41% Midterm / 43% Final / 16% Quiz**'e değişti (yeni
  bir Quiz bileşeni eklendi — en az 5 quiz, en düşüğü düşülüyor; formda "Quiz Ortalaması" olarak tek kümülatif
  yüzde girdisi alınıyor, NS102'deki Active Lecture/Recitation girdi deseniyle aynı mantık). **Attendance artık
  puan değil** — syllabus'ta devamsızlık, puana eklenen 10 puanlık bir bileşen değil, harf notundan basamak
  düşüren bir ceza sistemi (devam oranına göre -1 ile -5 basamak arası). Kod artık `devam` (%) girdisini alıp
  hangi ceza aralığına girdiğini `uyari_metni` ile kullanıcıya açıklıyor (puana yansıtmıyor, çünkü harf notu
  zaten hoca tarafından çan eğrisiyle belirleniyor — `cizgi_notu=True`). Ayrıca Take-Home Exercise (THE)
  ortalamasının ≥50 olması gerektiği (yoksa dersten kalma) yeni bir geçme şartı olarak `uyari_metni`'ne eklendi.
  Eski `bonus_uyari=True` flag'i kaldırıldı — yeni syllabus'ta hiçbir bonus mekanizması yok.
- **TLL101** — hiçbir fark yok, kod ve form syllabus ile birebir örtüşüyor (katılım/mt/final/tez ağırlıkları,
  5 kısa quiz best-4, 2 uzun quiz, bonus +3, harf notu tablosu). Değişiklik yapılmadı.

**Bekleniyor (2/6):** MATH101 ve NS101 — kullanıcı güncel syllabusları henüz yüklemedi, gelince aynı şekilde
`app.py` + ilgili template karşılaştırılıp güncellenecek.
