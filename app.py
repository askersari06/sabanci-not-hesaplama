import os
from decimal import Decimal, ROUND_HALF_UP
from functools import wraps
from flask import Flask, render_template, request

app = Flask(__name__)
app.config['GA_MEASUREMENT_ID'] = os.environ.get('GA_MEASUREMENT_ID', '')


@app.context_processor
def inject_ga():
    return {'ga_measurement_id': app.config['GA_MEASUREMENT_ID'] or None}


# --- GPA HESAPLAMA VERİLERİ ---
DERSLER = [
    {"kod": "AL102", "ad": "Akademik Okuryazarlıklar", "kredi": 3},
    {"kod": "ACC201", "ad": "Finansal Muhasebe ve Raporlamaya Giriş", "kredi": 3},
    {"kod": "CS201", "ad": "Programlamanın Temelleri", "kredi": 3},
    {"kod": "CS204", "ad": "İleri Programlama", "kredi": 3},
    {"kod": "CS300", "ad": "Veri Yapıları", "kredi": 3},
    {"kod": "CS301", "ad": "Algoritmalar", "kredi": 3},
    {"kod": "ECON201", "ad": "Oyunlar ve Stratejiler", "kredi": 3},
    {"kod": "ENS203", "ad": "Elektronik Devreler I", "kredi": 3},
    {"kod": "ENS205", "ad": "Malzeme Bilimine Giriş", "kredi": 3},
    {"kod": "ENS208", "ad": "Endüstri Mühendisliğine Giriş", "kredi": 3},
    {"kod": "FIN301", "ad": "Finansal Yönetim", "kredi": 3},
    {"kod": "HART234", "ad": "Sanatta Klasik Mitoloji", "kredi": 3},
    {"kod": "HIST191", "ad": "Atatürk İlkeleri ve İnkılap Tarihi I", "kredi": 2},
    {"kod": "HIST192", "ad": "Atatürk İlkeleri ve İnkılap Tarihi II", "kredi": 2},
    {"kod": "HUM202", "ad": "Batı Sanatının Büyük Eserleri", "kredi": 3},
    {"kod": "HUM311", "ad": "Edebiyatta Büyük Eserler: Modernite Öncesi Dünya", "kredi": 3},
    {"kod": "IE303", "ad": "Karar Ekonomisi", "kredi": 3},
    {"kod": "IE305", "ad": "Benzetim", "kredi": 3},
    {"kod": "IE311", "ad": "Yöneylem Araştırması I", "kredi": 3},
    {"kod": "IE312", "ad": "Yöneylem Araştırması II", "kredi": 3},
    {"kod": "IE405", "ad": "Karar Analizi", "kredi": 3},
    {"kod": "IF100", "ad": "Problem Çözümünde Bilişimsel Yaklaşımlar", "kredi": 3},
    {"kod": "MGMT402", "ad": "Girişimcilik", "kredi": 3},
    {"kod": "MGMT499", "ad": "Serbest Çalışma", "kredi": 3},
    {"kod": "MATH101", "ad": "Diferansiyel ve İntegral Hesap I", "kredi": 3},
    {"kod": "MATH102", "ad": "Diferansiyel ve İntegral Hesap II", "kredi": 3},
    {"kod": "MATH201", "ad": "Doğrusal Cebir", "kredi": 3},
    {"kod": "MATH202", "ad": "Diferansiyel Denklemler", "kredi": 3},
    {"kod": "MATH203", "ad": "Olasılığa Giriş", "kredi": 3},
    {"kod": "MATH204", "ad": "Kesikli Matematik", "kredi": 3},
    {"kod": "MATH306", "ad": "İstatistiksel Modelleme", "kredi": 3},
    {"kod": "NS101", "ad": "Doğa ve Bilim I", "kredi": 4},
    {"kod": "NS102", "ad": "Doğa ve Bilim II", "kredi": 4},
    {"kod": "PSY201", "ad": "Zihin ve Davranış", "kredi": 3},
    {"kod": "SPS101", "ad": "İnsan ve Toplum I", "kredi": 3},
    {"kod": "SPS102", "ad": "İnsan ve Toplum II", "kredi": 3},
    {"kod": "SPS303", "ad": "Hukuk ve Etik", "kredi": 3},
    {"kod": "TLL101", "ad": "Türk Dili ve Edebiyatı I", "kredi": 2},
    {"kod": "TLL102", "ad": "Türk Dili ve Edebiyatı II", "kredi": 2},
    {"kod": "VA328", "ad": "Sayısal ve Fotografik Görüntüleme", "kredi": 3},
    {"kod": "PROJ201", "ad": "Lisans Proje Dersi", "kredi": 1},
    {"kod": "ACC301", "ad": "Yönetim Muhasebesi", "kredi": 3},
    {"kod": "ACC405", "ad": "Finansal Tablo Analizi", "kredi": 3},
    {"kod": "ANTH214", "ad": "Kültür Eleştirisi Olarak Antropoloji", "kredi": 3},
    {"kod": "ANTH255", "ad": "Yerel Kültürler, Global Güçler", "kredi": 3},
    {"kod": "ANTH321", "ad": "Göç ve Kent Antropolojisi", "kredi": 3},
    {"kod": "ANTH326", "ad": "Bedenin Antropolojisi", "kredi": 3},
    {"kod": "ANTH340", "ad": "Antropoloji, Toplumsal Cinsiyet ve Cinsellik", "kredi": 3},
    {"kod": "ANTH468", "ad": "Etnografi: Antropolojide Saha Çalışması ve Sahayı Yazmak", "kredi": 3},
    {"kod": "BIO301", "ad": "Moleküler Biyoloji", "kredi": 4},
    {"kod": "BIO303", "ad": "Genetik", "kredi": 4},
    {"kod": "BIO304", "ad": "Biyolojik İşlev ve Yapı", "kredi": 3},
    {"kod": "BIO306", "ad": "Mikrobiyoloji", "kredi": 4},
    {"kod": "BIO308", "ad": "Bitki Fizyolojisi", "kredi": 3},
    {"kod": "BIO310", "ad": "Biyoinformatiğe Giriş", "kredi": 3},
    {"kod": "BIO321", "ad": "Biyokimya I", "kredi": 4},
    {"kod": "BIO322", "ad": "Biyokimya II", "kredi": 3},
    {"kod": "BIO330", "ad": "Çevresel Bitki Biyolojisi", "kredi": 3},
    {"kod": "BIO332", "ad": "Hücre Biyolojisi", "kredi": 4},
    {"kod": "BIO335", "ad": "Biyolojide Deneysel Teknikler", "kredi": 3},
    {"kod": "BIO363", "ad": "Ekoloji", "kredi": 3},
    {"kod": "BIO407", "ad": "Çokhücreli  Organizasyon", "kredi": 3},
    {"kod": "BIO415", "ad": "Bitki Besleme", "kredi": 3},
    {"kod": "BIO421", "ad": "Doku Mühendisliği", "kredi": 3},
    {"kod": "BIO423", "ad": "Nörobiyoloji", "kredi": 3},
    {"kod": "BIO436", "ad": "Kanser Biyolojisi", "kredi": 3},
    {"kod": "BIO444", "ad": "Biyomühendislik", "kredi": 3},
    {"kod": "BIO446", "ad": "Yaşlanma Biyolojisi", "kredi": 3},
    {"kod": "BIO452", "ad": "İmmünoloji", "kredi": 3},
    {"kod": "BIO460", "ad": "Evrim", "kredi": 3},
    {"kod": "BIO467", "ad": "Sinyal İletisi", "kredi": 3},
    {"kod": "BIO468", "ad": "Gen Regülasyonu ve Hastalıklar", "kredi": 3},
    {"kod": "CHEM202", "ad": "Kimyasal Kinetik", "kredi": 4},
    {"kod": "CHEM212", "ad": "Mühendisler için Genel Kimya", "kredi": 3},
    {"kod": "CHEM301", "ad": "İnorganik Kimya", "kredi": 3},
    {"kod": "CHEM302", "ad": "Analitik Kimya", "kredi": 4},
    {"kod": "CHEM405", "ad": "Elektrokimya", "kredi": 3},
    {"kod": "CONF300", "ad": "Çatışma Analizi ve Çözümü", "kredi": 3},
    {"kod": "CONF400", "ad": "Uluslararası Çatışma ve Barış", "kredi": 3},
    {"kod": "CONF431", "ad": "Uyuşmazlık Çözümü Uygulamaları", "kredi": 3},
    {"kod": "CS302", "ad": "Biçimsel Diller ve Otomatlar Kuramı", "kredi": 3},
    {"kod": "CS303", "ad": "Mantık ve Sayısal Sistem Tasarımı", "kredi": 4},
    {"kod": "CS305", "ad": "Programlama Dilleri", "kredi": 3},
    {"kod": "CS306", "ad": "Veri Tabanı Sistemleri", "kredi": 3},
    {"kod": "CS307", "ad": "İşletim Sistemleri", "kredi": 3},
    {"kod": "CS308", "ad": "Yazılım Mühendisliği", "kredi": 4},
    {"kod": "CS310", "ad": "Mobil Uygulama Geliştirme", "kredi": 3},
    {"kod": "CS400", "ad": "Bilgisayar Biliminde Mantık", "kredi": 3},
    {"kod": "CS401", "ad": "Bilgisayar Mimarileri", "kredi": 4},
    {"kod": "CS403", "ad": "Dağıtık Sistemler", "kredi": 3},
    {"kod": "CS404", "ad": "Yapay Zeka", "kredi": 3},
    {"kod": "CS405", "ad": "Bilgisayar Grafikleri", "kredi": 3},
    {"kod": "CS406", "ad": "Paralel Hesaplama", "kredi": 3},
    {"kod": "CS407", "ad": "Bilgisayarla Hesaplamanın Kuramsal Temelleri", "kredi": 3},
    {"kod": "CS408", "ad": "Bilgisayar Ağları", "kredi": 3},
    {"kod": "CS411", "ad": "Kriptografi", "kredi": 3},
    {"kod": "CS412", "ad": "Makine Öğrenmesi", "kredi": 3},
    {"kod": "CS414", "ad": "Ağ Bilimi", "kredi": 3},
    {"kod": "CS415", "ad": "Derin öğrenmeye giriş", "kredi": 3},
    {"kod": "CS419", "ad": "Sayısal Görüntü ve Video Çözümleme", "kredi": 3},
    {"kod": "CS432", "ad": "Bilgisayar ve Bilgisayar Ağları Güvenliği", "kredi": 3},
    {"kod": "CS435", "ad": "Kuantum Programlama I", "kredi": 3},
    {"kod": "CS436", "ad": "Bulut Bilisim", "kredi": 3},
    {"kod": "CS437", "ad": "Siber Güvenlik Pratikleri ve Uygulamaları", "kredi": 3},
    {"kod": "CS438", "ad": "&gt;Blok Zinciri: Güvenlik ve Uygulamaları", "kredi": 3},
    {"kod": "CS440", "ad": "&gt;Kuantum Programlama II", "kredi": 3},
    {"kod": "CS442", "ad": "Yazılım Tasarım Desenleri", "kredi": 3},
    {"kod": "CS445", "ad": "Doğal Dil İşleme", "kredi": 3},
    {"kod": "CS447", "ad": "Immersif Sistemler Gelistirme", "kredi": 3},
    {"kod": "CS449", "ad": "İnsan Bilgisayar Etkileşimi", "kredi": 3},
    {"kod": "CS455", "ad": "Büyük Dil Modelleri: Kuramsal Temeller ve Pratik Uygulamalar", "kredi": 3},
    {"kod": "CS460", "ad": "Otomatik Hata Ayıklama", "kredi": 3},
    {"kod": "CS48004", "ad": "CS’de Özel Konular: Çevik Yazılım Geliştirme", "kredi": 3},
    {"kod": "CS48006", "ad": "CS’de Özel Konular: Merkeziyetsiz Finans", "kredi": 3},
    {"kod": "CS48008", "ad": "CS’de Özel Konular: Kötü Amaçli Yazilim Analizi ve Tespit Etme", "kredi": 3},
    {"kod": "CS48010", "ad": "", "kredi": 3},
    {"kod": "CS48011", "ad": "CS&#039;de Özel Konular: Yapay Zeka için Evrim ve Biyoloji", "kredi": 3},
    {"kod": "CS48012", "ad": "CS&#039;de Özel Konular: Agentik Yapay Zeka Sistemleri: Mimari ve Yaygınlaştırma", "kredi": 3},
    {"kod": "CS48013", "ad": "CS&#039;de Özel Konular: İnsan Merkezli Yapay Zeka: Yöntemleri", "kredi": 3},
    {"kod": "CULT322", "ad": "Gençlik Kültürleri", "kredi": 3},
    {"kod": "CULT355", "ad": "Kent Mekanları ve Kültürleri", "kredi": 3},
    {"kod": "CULT361", "ad": "Sözlü Tarih", "kredi": 3},
    {"kod": "CULT368", "ad": "Küreselleşme ve Sağlık Eşitsizlikleri", "kredi": 3},
    {"kod": "CULT370", "ad": "Gündelik Hayat", "kredi": 3},
    {"kod": "CULT391", "ad": "Türkiye&#039;de Kültür: Eleştirel Yaklaşımlar", "kredi": 3},
    {"kod": "CULT399", "ad": "Serbest Çalışma", "kredi": 3},
    {"kod": "CULT432", "ad": "Modernizm/Postmodernizm", "kredi": 3},
    {"kod": "CULT453", "ad": "Göç Mekanları", "kredi": 3},
    {"kod": "DSA201", "ad": "Veri Bilimi için İleri Programlama", "kredi": 3},
    {"kod": "DSA210", "ad": "Veri Bilimine Giriş", "kredi": 3},
    {"kod": "DSA301", "ad": "Veri Görselleştirme", "kredi": 3},
    {"kod": "DSA428", "ad": "Büyük Veri İşleme", "kredi": 3},
    {"kod": "DSA440", "ad": "Veri ve Yapay Zeka Etiği", "kredi": 3},
    {"kod": "DSA473", "ad": "Zaman Serileri ve Tahmin Modelleri", "kredi": 3},
    {"kod": "DSA492", "ad": "Mezuniyet Projesi", "kredi": 3},
    {"kod": "ECON202", "ad": "Makroekonomi", "kredi": 3},
    {"kod": "ECON204", "ad": "Mikroekonomi", "kredi": 3},
    {"kod": "ECON301", "ad": "Ekonometri", "kredi": 3},
    {"kod": "ECON310", "ad": "Oyun Teorisi", "kredi": 3},
    {"kod": "ECON312", "ad": "Davranış Ekonomisi", "kredi": 3},
    {"kod": "ECON320", "ad": "Kamu Ekonomisi", "kredi": 3},
    {"kod": "ECON321", "ad": "Eğitim Ekonomisi ve Politikası", "kredi": 3},
    {"kod": "ECON322", "ad": "Sağlık Ekonomisi ve Politikası", "kredi": 3},
    {"kod": "ECON323", "ad": "Enerji ve Çevre Ekonomisi", "kredi": 3},
    {"kod": "ECON330", "ad": "Endüstriyel Organizasyon", "kredi": 3},
    {"kod": "ECON340", "ad": "Uluslararası Ekonomi", "kredi": 3},
    {"kod": "ECON345", "ad": "Uluslararası Finans", "kredi": 3},
    {"kod": "ECON350", "ad": "Finansal Kurumlar ve Piyasalar", "kredi": 3},
    {"kod": "ECON360", "ad": "İleri Makroekonomi", "kredi": 3},
    {"kod": "ECON370", "ad": "İleri Mikroekonomi", "kredi": 3},
    {"kod": "ECON399", "ad": "Serbest Çalışma", "kredi": 3},
    {"kod": "ECON400", "ad": "Ekonomik Düşünce Tarihi", "kredi": 3},
    {"kod": "ECON401", "ad": "Uygulamalı Ekonometri", "kredi": 3},
    {"kod": "ECON405", "ad": "Hukuk ve İktisat", "kredi": 3},
    {"kod": "ECON407", "ad": "Avrupa Bütünleşmesinin Ekonomi Politiği", "kredi": 3},
    {"kod": "ECON414", "ad": "Uygulamalı Makroekonomi", "kredi": 3},
    {"kod": "ECON415", "ad": "İleri Endüstriyel Organizasyon", "kredi": 3},
    {"kod": "ECON420", "ad": "Büyüme ve Kalkınma", "kredi": 3},
    {"kod": "ECON430", "ad": "Emek Ekonomisi", "kredi": 3},
    {"kod": "ECON435", "ad": "Kesikli Tercih Yöntemleri", "kredi": 3},
    {"kod": "ECON481", "ad": "İleri Mikroekonomik Teori I", "kredi": 4},
    {"kod": "ECON482", "ad": "İleri Mikroekonomik Teori II", "kredi": 4},
    {"kod": "ECON483", "ad": "İleri Makroekonomik Teori I", "kredi": 4},
    {"kod": "ECON484", "ad": "İleri Makroekonomik Teori II", "kredi": 4},
    {"kod": "ECON488", "ad": "Eşleşme ve Piyasalar", "kredi": 3},
    {"kod": "ECON492", "ad": "Türkiye Ekonomisi Üzerine Seminerler", "kredi": 3},
    {"kod": "ECON494", "ad": "Mekânsal Veriler Bilimi", "kredi": 3},
    {"kod": "ECON495", "ad": "Makina Öğrenmesi ile Siyasa Değerlendirme", "kredi": 3},
    {"kod": "EE200", "ad": "Elektronik Devre Uygulamaları", "kredi": 2},
    {"kod": "EE202", "ad": "Elektronik Devreler II", "kredi": 3},
    {"kod": "EE302", "ad": "Sayısal Tümleşik Devreler", "kredi": 3},
    {"kod": "EE303", "ad": "Analog Tümleşik Devreler", "kredi": 3},
    {"kod": "EE306", "ad": "Radyo Frekansı ve Mikrodalga Tasarımına Giriş", "kredi": 3},
    {"kod": "EE307", "ad": "Yarıiletken Fiziği ve Devreleri", "kredi": 3},
    {"kod": "EE308", "ad": "Mikroişlemci Tabanlı Sistem Tasarımı", "kredi": 4},
    {"kod": "EE310", "ad": "Donanım Tanımlama Dilleri", "kredi": 3},
    {"kod": "EE311", "ad": "Sinyal İşleme ve Bilgi Sistemlerine Giriş", "kredi": 3},
    {"kod": "EE312", "ad": "Kesikli-Zaman İşaret ve Sistemleri", "kredi": 3},
    {"kod": "EE313", "ad": "Komünikasyon Sistemlerine  Giriş", "kredi": 3},
    {"kod": "EE314", "ad": "Sayısal Komünikasyon", "kredi": 3},
    {"kod": "EE321", "ad": "Sayısal Devrelere Giriş", "kredi": 4},
    {"kod": "EE401", "ad": "Çok Büyük Ölçekli Tümleşik Sistem Tasarımı 1", "kredi": 3},
    {"kod": "EE402", "ad": "VLSI II: RISC-V Mimarisi Kullanan Yonga-üstü (SoC) Uygulamaya Özel Tümleşik Devreler (ASIC)", "kredi": 3},
    {"kod": "EE403", "ad": "Optoelektronik", "kredi": 3},
    {"kod": "EE404", "ad": "Mikroelektromekanik Sistemlere Giriş", "kredi": 3},
    {"kod": "EE405", "ad": "İletişim Devreleri Tasarımı", "kredi": 3},
    {"kod": "EE406", "ad": "Telsiz Haberleşme için Antenler ve Propagasyon", "kredi": 3},
    {"kod": "EE407", "ad": "Mikroelektronik Üretim", "kredi": 3},
    {"kod": "EE408", "ad": "Yarıiletken Devrelerin Modellenmesi", "kredi": 3},
    {"kod": "EE409", "ad": "Mikrodalga", "kredi": 3},
    {"kod": "EE410", "ad": "Enformasyon ve Kodlama Teorisi", "kredi": 3},
    {"kod": "EE411", "ad": "RF Entegre Devreler I", "kredi": 3},
    {"kod": "EE412", "ad": "RF Entegre Devreler - II", "kredi": 3},
    {"kod": "EE413", "ad": "Telsiz Haberleşme", "kredi": 3},
    {"kod": "EE414", "ad": "Multimedya Komünikasyon", "kredi": 3},
    {"kod": "EE415", "ad": "Sayısal Konuşma ve Ses İşleme", "kredi": 3},
    {"kod": "EE417", "ad": "Bilgisayarlarla Görme", "kredi": 3},
    {"kod": "EE419", "ad": "Sinyal İşleme Tasarım ve Uygulaması", "kredi": 3},
    {"kod": "EE420", "ad": "Faz Dizili Sistemler ve Radar ve Kablosuz Haberleşme Uygulamaları", "kredi": 3},
    {"kod": "EE423", "ad": "Gömülü Sistemler", "kredi": 3},
    {"kod": "EE426", "ad": "Heterojen Hesaplama ve Yonga-üzeri-Sistem", "kredi": 3},
    {"kod": "EE440", "ad": "Karışık Sinyalli Tümleşik Devreler", "kredi": 3},
    {"kod": "EE444", "ad": "Optik", "kredi": 3},
    {"kod": "EE473", "ad": "Biyomedikal Düzenler", "kredi": 3},
    {"kod": "EE48008", "ad": "EE&#039;de Özel Konular: Heterojen Hesaplama ve Yonga-üzeri-Sistem", "kredi": 3},
    {"kod": "EE48009", "ad": "EE&#039;de Özel Konular: Haberleşme Sistemleri için Makine Öğrenmesi", "kredi": 3},
    {"kod": "EE48010", "ad": "EE&#039;de Özel Konular: Beyin-Bilgisayar Arayüzleri", "kredi": 3},
    {"kod": "EE48011", "ad": "Güvenli ve Enerji Kısıtlı Entegre Biyoelektronik Sistemler", "kredi": 3},
    {"kod": "EE48012", "ad": "Elektrik-Elektronik Mühendisliğinde Özel Konular: Makine Öğrenmesinde Güvenlik, Gizlilik ve Dayanıklılık", "kredi": 3},
    {"kod": "EE48013", "ad": "EE&#039;de Özel Konular: Yapay Zekâ için Donanım", "kredi": 3},
    {"kod": "ENG101", "ad": "Birinci Yıl İngilizcesi I", "kredi": 3},
    {"kod": "ENG300", "ad": "İş yaşamında İngilizce İletişim Becerileri", "kredi": 3},
    {"kod": "ENRG220", "ad": "Önümüzdeki Yılda Dünya Enerji Görünümü", "kredi": 3},
    {"kod": "ENRG301", "ad": "Enerji Sistemleri ve Çevre", "kredi": 3},
    {"kod": "ENRG315", "ad": "Enerji", "kredi": 3},
    {"kod": "ENRG322", "ad": "Batarya Bilimi ve Mühendisligi", "kredi": 3},
    {"kod": "ENRG401", "ad": "Enerji: Tedarik Zinciri, Ekonomisi ve Jeopolitikası", "kredi": 3},
    {"kod": "ENRG420", "ad": "Enerji Sistemleri Eniyilemesi", "kredi": 3},
    {"kod": "ENRG423", "ad": "Elektrik Güç Sistemleri: İşleyiş, Teknoloji ve Ekonomi", "kredi": 3},
    {"kod": "ENRG424", "ad": "Pil Hücresi Tasarimi, Modellemesi ve Batarya Paketi Gelistirmesi", "kredi": 3},
    {"kod": "ENRG426", "ad": "Batarya Yönetim Sistemleri", "kredi": 3},
    {"kod": "ENS201", "ad": "Elektromagnetizm I", "kredi": 3},
    {"kod": "ENS202", "ad": "Termodinamik", "kredi": 3},
    {"kod": "ENS204", "ad": "Mekanik", "kredi": 3},
    {"kod": "ENS206", "ad": "Sistem Modellemesi ve Kontrol", "kredi": 3},
    {"kod": "ENS207", "ad": "Enerji Sistemlerine Giriş", "kredi": 3},
    {"kod": "ENS209", "ad": "Bilgisayar Destekli Tasarım ve Katı Modellemeye Giriş", "kredi": 3},
    {"kod": "ENS210", "ad": "İşlemsel Biyoloji", "kredi": 3},
    {"kod": "ENS211", "ad": "Sinyaller", "kredi": 3},
    {"kod": "ENS214", "ad": "Dinamik", "kredi": 3},
    {"kod": "ENS216", "ad": "Bilişim Sistemleri: Tarihsel Perspektif", "kredi": 3},
    {"kod": "ENS303", "ad": "Uzay Teknolojisi&#039;ne Giriş", "kredi": 3},
    {"kod": "ENS311", "ad": "Numerik Analiz", "kredi": 3},
    {"kod": "ENS410", "ad": "İleri Katı Modelleme Teknikleri", "kredi": 3},
    {"kod": "ENS413", "ad": "Nanobilimde Deneysel Yöntemler I", "kredi": 3},
    {"kod": "ENS414", "ad": "Nanobilimde Deneysel Yöntemler II", "kredi": 3},
    {"kod": "ENS48014", "ad": "Mühendislikte Özel Konular: Opto-Nano ve Mikro-Elektro-Mekanik ve Elektro-Kimyasal Sistemler", "kredi": 3},
    {"kod": "ENS491", "ad": "Mezuniyet Projesi (Tasarım)", "kredi": 1},
    {"kod": "ENS492", "ad": "Mezuniyet Projesi (Uygulama)", "kredi": 3},
    {"kod": "ENT201", "ad": "Girişimciliğin Temelleri", "kredi": 3},
    {"kod": "FIN401", "ad": "Şirketler Finansmanı", "kredi": 3},
    {"kod": "FIN402", "ad": "Yatırımlar", "kredi": 3},
    {"kod": "FIN403", "ad": "Finansal Türevler", "kredi": 3},
    {"kod": "FIN405", "ad": "Şirket Birleşme ve Devralmaları", "kredi": 3},
    {"kod": "FIN406", "ad": "Davranışsal Finans", "kredi": 3},
    {"kod": "FIN407", "ad": "Girisimcilik ve Girisim Sermayesi", "kredi": 3},
    {"kod": "FIN409", "ad": "Bankacılık ve Finansal Aracılık", "kredi": 3},
    {"kod": "FIN410", "ad": "Finansal Teknolojiler", "kredi": 3},
    {"kod": "FIN499", "ad": "Servet Yönetimi", "kredi": 3},
    {"kod": "FRE110", "ad": "Temel Düzeyde Fransızca I", "kredi": 3},
    {"kod": "FRE120", "ad": "Temel Düzeyde Fransızca II", "kredi": 3},
    {"kod": "FRE130", "ad": "Orta Düzeyde Fransızca I", "kredi": 3},
    {"kod": "FRE140", "ad": "Orta Düzeyde Fransızca II", "kredi": 3},
    {"kod": "GEN341", "ad": "Cinsiyet ve Toplum", "kredi": 3},
    {"kod": "GEN343", "ad": "Toplumsal Cinsiyet ve Cinsellik Çalışmaları: Seçilmiş Konular", "kredi": 3},
    {"kod": "GEN385", "ad": "Göçler ve Aile", "kredi": 3},
    {"kod": "GEN399", "ad": "Toplumsal Cinsiyet Alanında Serbest Çalışma", "kredi": 3},
    {"kod": "GEN410", "ad": "Toplumsal Cinsiyet ve Siyaset", "kredi": 3},
    {"kod": "GEN442", "ad": "Savaş, Hafıza ve Toplumsal Cinsiyet", "kredi": 3},
    {"kod": "GEN444", "ad": "Türkiye&#039;de Toplumsal Cinsiyet ve Cinsellik", "kredi": 3},
    {"kod": "GEN480", "ad": "Erkekler ve Erkekliklerz", "kredi": 3},
    {"kod": "GER110", "ad": "Temel Düzeyde Almanca I", "kredi": 3},
    {"kod": "GER120", "ad": "Temel Düzeyde Almanca II", "kredi": 3},
    {"kod": "GER130", "ad": "Orta Düzeyde Almanca I", "kredi": 3},
    {"kod": "GER140", "ad": "Orta Düzeyde Almanca II", "kredi": 3},
    {"kod": "HART292", "ad": "Modern Sanattan Çağdaş Sanata", "kredi": 3},
    {"kod": "HART293", "ad": "Çağdaş Sanat", "kredi": 3},
    {"kod": "HART320", "ad": "Kadın Sanatçılar", "kredi": 3},
    {"kod": "HART413", "ad": "Türkiye&#039;de Görsel Sanatlar", "kredi": 3},
    {"kod": "HART425", "ad": "Müzede Sanat ve Tarih", "kredi": 3},
    {"kod": "HART426", "ad": "Leonardo ve Mikelanj: Rönesans&#039;ın Kahramanları", "kredi": 3},
    {"kod": "HART432", "ad": "45 Sonrası Amerikan Sanatı", "kredi": 3},
    {"kod": "HIST233", "ad": "Doğuda ve Batıda Ortaçağ Kahramanı", "kredi": 3},
    {"kod": "HIST335", "ad": "İslam Dünyasında Barut İmparatorlukları, 1450-1800", "kredi": 3},
    {"kod": "HIST349", "ad": "Yakın Çağ Diplomasi Tarihi II (1945-2004)", "kredi": 3},
    {"kod": "HIST371", "ad": "Bir Kentin Tarihi II : Osmanlı İstanbulu, 1450-1900", "kredi": 3},
    {"kod": "HIST439", "ad": "Osmanlı İmparatorluğu’nda Hıristiyanlar", "kredi": 3},
    {"kod": "HIST440", "ad": "Geç Dönem Osmanlı Suriyesi", "kredi": 3},
    {"kod": "HIST445", "ad": "Orta Çağ Orta Doğusu&#039;nda Sıradan Yaşamlar", "kredi": 3},
    {"kod": "HIST489", "ad": "İmparatorluktan Cumhuriyete : Türk Milliyetçiliği ve Ulus-Devleti", "kredi": 3},
    {"kod": "HUM201", "ad": "Edebiyatın Büyük Eserleri", "kredi": 3},
    {"kod": "HUM207", "ad": "Batı Felsefesinin Büyük Eserleri", "kredi": 3},
    {"kod": "HUM312", "ad": "Modern Sanatın Büyük Eserleri", "kredi": 3},
    {"kod": "HUM317", "ad": "Ahlak Felsefesinin Büyük Eserleri", "kredi": 3},
    {"kod": "HUM321", "ad": "Edebiyatta Büyük Eserler: Modern Dünya", "kredi": 3},
    {"kod": "HUM322", "ad": "Sanatta Büyük Eserler: Modernite Öncesi Dünya", "kredi": 3},
    {"kod": "HUM371", "ad": "Edebiyatta Büyük Eserler: İslam Dünyası", "kredi": 3},
    {"kod": "HUM413", "ad": "Batı Müziğinde Türler ve Stiller", "kredi": 3},
    {"kod": "HUM414", "ad": "Klasik Batı Müziğinde Oryantalizm", "kredi": 3},
    {"kod": "IE304", "ad": "Üretim - Hizmet Sistemlerinin Plan.veTasarımı", "kredi": 3},
    {"kod": "IE309", "ad": "İmalat İşlemleri I", "kredi": 3},
    {"kod": "IE313", "ad": "Yöneylem Araştırması III", "kredi": 3},
    {"kod": "IE401", "ad": "Üretim ve Hizmet Sistemleri Yönetimi", "kredi": 3},
    {"kod": "IE402", "ad": "Bütünleşik İmalat Sistemleri", "kredi": 3},
    {"kod": "IE403", "ad": "Kalite Panlaması ve Kontrolü", "kredi": 3},
    {"kod": "IE404", "ad": "Dijital Dönüşüm", "kredi": 3},
    {"kod": "IE409", "ad": "Proje Çizelgeleme ve Yönetimi", "kredi": 3},
    {"kod": "IE411", "ad": "Büyük Boyutlu Sistemlerin  Modellemesi ve Analizi", "kredi": 3},
    {"kod": "IE413", "ad": "Bilgi Sistemleri", "kredi": 3},
    {"kod": "IE414", "ad": "İmalat ve Dijitalizasyon Stratejileri", "kredi": 3},
    {"kod": "IE416", "ad": "Eklemeli Üretim", "kredi": 3},
    {"kod": "IE430", "ad": "Lojistik Sistemleri Planlama ve Tasarımı", "kredi": 3},
    {"kod": "IE432", "ad": "Finansta Rassal Modeller", "kredi": 3},
    {"kod": "IE435", "ad": "Üretim Dinamikleri ve Kontrolü", "kredi": 3},
    {"kod": "IE436", "ad": "Finansta Monte Carlo Metotlari", "kredi": 3},
    {"kod": "IE451", "ad": "Veri Analitigi ve Optimizasyon", "kredi": 3},
    {"kod": "IE454", "ad": "Tedarik Zinciri Analizi", "kredi": 3},
    {"kod": "IE48002", "ad": "Endüstri Mühendisliği’nde Özel Konular: R ile İleri İstatistik", "kredi": 3},
    {"kod": "IE48005", "ad": "Endüstri Mühendisliği’nde Özel Konular: Dijital İmalat", "kredi": 3},
    {"kod": "IF200", "ad": "Hayal, Gerçek, Bilim ve Toplum", "kredi": 3},
    {"kod": "IF201", "ad": "Gıda Üzerine: Bilimsel, Teknolojik ve Politik Yaklaşımlar", "kredi": 3},
    {"kod": "IF301", "ad": "Bilim ve Teknolojide Toplumsal Cinsiyet", "kredi": 3},
    {"kod": "IF333", "ad": "Yaratıcılık, İnovasyon ve Girişimcilik", "kredi": 3},
    {"kod": "IF402", "ad": "Malzemelerde Sürdürülebilirlik ve Döngüsellik", "kredi": 3},
    {"kod": "IF405", "ad": "Sanat Eserleri Üzerine Bilimsel Araştırmalar", "kredi": 3},
    {"kod": "IF467", "ad": "Karar, Psikoloji ve Beyin", "kredi": 3},
    {"kod": "IR201", "ad": "Uluslararası İlişkiler Teorisi", "kredi": 3},
    {"kod": "IR301", "ad": "Küreselleşme ve Uluslararası İlişkiler", "kredi": 3},
    {"kod": "IR341", "ad": "Küresel İdare", "kredi": 3},
    {"kod": "IR342", "ad": "Türk Dış Politikası", "kredi": 3},
    {"kod": "IR391", "ad": "Uluslararası Ekonomi Politikası", "kredi": 3},
    {"kod": "IR392", "ad": "Dış Politika Analizi", "kredi": 3},
    {"kod": "IR394", "ad": "Dünya Politikaları", "kredi": 3},
    {"kod": "IR402", "ad": "Avrupa&#039;da Türkiye", "kredi": 3},
    {"kod": "IR405", "ad": "Avrupa Dış Politikası", "kredi": 3},
    {"kod": "IR410", "ad": "Uluslararası Güvenlik", "kredi": 3},
    {"kod": "IR489", "ad": "İnsan Hakları ve Dünya Düzeni", "kredi": 3},
    {"kod": "LAW311", "ad": "Uluslararası Hukuk", "kredi": 3},
    {"kod": "LAW312", "ad": "Karşılaştırmalı Anayasa Hukuku", "kredi": 3},
    {"kod": "LIT212", "ad": "Metin Kültür Bağlam Çözümlemeleri", "kredi": 3},
    {"kod": "LIT359", "ad": "Edebiyat, İdeoloji ve Direniş", "kredi": 3},
    {"kod": "LIT394", "ad": "Modern Türk Edebiyatı", "kredi": 3},
    {"kod": "LIT440", "ad": "Edebiyat ve Psikanaliz", "kredi": 3},
    {"kod": "LIT445", "ad": "Edebiyatta Toplumsal Cinsiyet ve Cinsellik", "kredi": 3},
    {"kod": "MAT204", "ad": "Malzemelerin Elektrik, Optik ve Manyetik Özellikleri", "kredi": 3},
    {"kod": "MAT206", "ad": "Malzemelerin Kinetik", "kredi": 3},
    {"kod": "MAT302", "ad": "Polimer Kimyası", "kredi": 4},
    {"kod": "MAT305", "ad": "Polimer Muhendisligi: Temel Prensipler", "kredi": 3},
    {"kod": "MAT306", "ad": "Nano-boyuttaki Malzemelerde Bilgisayar Teknikleri", "kredi": 3},
    {"kod": "MAT307", "ad": "Kompozit Malzemeler", "kredi": 3},
    {"kod": "MAT308", "ad": "Faz Diagramları", "kredi": 3},
    {"kod": "MAT309", "ad": "Malzeme Proseslerinde Taşınım Kavramları", "kredi": 3},
    {"kod": "MAT312", "ad": "Malzeme Nitelendirme", "kredi": 4},
    {"kod": "MAT314", "ad": "Malzemelerin Mekanik Özellikleri", "kredi": 3},
    {"kod": "MAT401", "ad": "Yüzey Bilimi ve Mühendisliği", "kredi": 3},
    {"kod": "MAT402", "ad": "Polimer Muhendisligi: Üretim ve Uygulamalar", "kredi": 3},
    {"kod": "MAT404", "ad": "Polimer Fiziği", "kredi": 3},
    {"kod": "MAT405", "ad": "İleri Malzeme Karakterizasyonu", "kredi": 4},
    {"kod": "MAT406", "ad": "Nanotasarlanmış Sistemlerin Üretimi", "kredi": 3},
    {"kod": "MAT408", "ad": "Seramik Malzemelere Giriş", "kredi": 3},
    {"kod": "MAT416", "ad": "Biyomalzeme Bilimi ve Biyouyumluluk", "kredi": 3},
    {"kod": "MAT422", "ad": "Cam Bilimi ve Mühendisliği", "kredi": 3},
    {"kod": "MAT423", "ad": "Çimento Kimyasi ve Teknolojisi", "kredi": 3},
    {"kod": "MAT424", "ad": "Ürün Tasarımında Malzeme Seçimi", "kredi": 3},
    {"kod": "MAT48000", "ad": "Malzeme Bilimi ve Nanomühendislik’de Özel Konular: Yapışma Bilimi Ve Mühendisliği", "kredi": 3},
    {"kod": "MAT48003", "ad": "MAT’da Özel Konular: Hasar Analizi", "kredi": 3},
    {"kod": "MAT48004", "ad": "MAT’da Özel Konular: Polimer Matris Kompozitler", "kredi": 3},
    {"kod": "MATH206", "ad": "Vektör Kalkulus", "kredi": 3},
    {"kod": "MATH212", "ad": "Doğrusal Cebir ve Diferansiyel Denklemler", "kredi": 4},
    {"kod": "MATH301", "ad": "Matematiksel  Analize Giriş", "kredi": 3},
    {"kod": "MATH305", "ad": "Kompleks Kalkülüs", "kredi": 3},
    {"kod": "MATH307", "ad": "Dinamik Sistemler", "kredi": 3},
    {"kod": "MATH311", "ad": "Cebire Giriş", "kredi": 3},
    {"kod": "MATH317", "ad": "Elementer Sayılar Teorisi", "kredi": 3},
    {"kod": "MATH318", "ad": "Kombinatoriğe Giriş", "kredi": 3},
    {"kod": "MATH322", "ad": "Kısmi Diferansiyel Denklemler", "kredi": 3},
    {"kod": "MATH409", "ad": "Defterimden Seçmeler", "kredi": 3},
    {"kod": "MATH410", "ad": "Stokastik Hesaplamaya Giriş", "kredi": 3},
    {"kod": "MATH414", "ad": "Sonlu Cisimler ve Uygulamaları I", "kredi": 3},
    {"kod": "MATH428", "ad": "Yaklaşım Yöntemlerine Giriş", "kredi": 3},
    {"kod": "MATH484", "ad": "Kuantum Algoritmalarına ve Post-Kuantum Kriptografiye Matematiksel Giriş", "kredi": 3},
    {"kod": "ME301", "ad": "Mekanik Sistemler I", "kredi": 3},
    {"kod": "ME302", "ad": "Mekanik Sistemler II", "kredi": 3},
    {"kod": "ME303", "ad": "Kontrol Sistem Tasarımı", "kredi": 3},
    {"kod": "ME304", "ad": "Hareket Kontrol Sistemleri", "kredi": 3},
    {"kod": "ME305", "ad": "Güç Elektroniği", "kredi": 3},
    {"kod": "ME307", "ad": "Akışkan Dinamiği", "kredi": 3},
    {"kod": "ME308", "ad": "Endüstriyel Kontrol", "kredi": 3},
    {"kod": "ME309", "ad": "Isı ve Kütle Transferi", "kredi": 3},
    {"kod": "ME312", "ad": "Mekanizma Analizi ve Sentezi", "kredi": 3},
    {"kod": "ME402", "ad": "Plazmonik", "kredi": 3},
    {"kod": "ME403", "ad": "Robot Bilime Giriş", "kredi": 4},
    {"kod": "ME405", "ad": "Mekanik Titresimler", "kredi": 3},
    {"kod": "ME408", "ad": "Mekatronik Sistem Tasarımı", "kredi": 3},
    {"kod": "ME409", "ad": "Mikrosistemlerin Temelleri", "kredi": 3},
    {"kod": "ME412", "ad": "Sonlu Elemanlar Yönetimine Giriş", "kredi": 3},
    {"kod": "ME415", "ad": "Hesaplamalı Analiz ve Benzetim", "kredi": 3},
    {"kod": "ME420", "ad": "Yenilenebilir ve Sürdürülebilir Enerji Sistemleri", "kredi": 3},
    {"kod": "ME425", "ad": "Otonom Mobil Robotik", "kredi": 4},
    {"kod": "ME435", "ad": "Mühendislik Sistemelerinde Ölçekleme", "kredi": 3},
    {"kod": "ME437", "ad": "Biyomekatronik", "kredi": 3},
    {"kod": "ME441", "ad": "Gelişmiş Araç Sistemleri", "kredi": 3},
    {"kod": "MGMT201", "ad": "Yönetime Giriş", "kredi": 3},
    {"kod": "MGMT203", "ad": "İşletmede Veri Analizi ve Araştırmaya Giriş", "kredi": 3},
    {"kod": "MGMT213", "ad": "Afet Farkındalığı ve Yardım Yönetimi", "kredi": 2},
    {"kod": "MGMT301", "ad": "Sürdürülebilirliğe Giriş", "kredi": 3},
    {"kod": "MGMT302", "ad": "Sürdürülebilirlik Değerlendirme Yöntemleri ve Araçları", "kredi": 3},
    {"kod": "MGMT309", "ad": "STK Yönetimi ve Etki Tasarımı: Örgütsel Yapılar, Konumlanma ve Sürdürülebilir Gelecekler", "kredi": 3},
    {"kod": "MGMT310", "ad": "İnsani Yardım Yönetimi ve Sürdürülebilirlik: Sivil Toplum, Krizler ve Yardım Ekonomileri", "kredi": 3},
    {"kod": "MGMT333", "ad": "İş Etiği ve Sosyal Sürdürülebilirlik", "kredi": 3},
    {"kod": "MGMT401", "ad": "Strateji", "kredi": 3},
    {"kod": "MGMT403", "ad": "Uluslarası İşletme Yönetimi", "kredi": 3},
    {"kod": "MGMT404", "ad": "Teknoloji Yönetimi", "kredi": 3},
    {"kod": "MGMT405", "ad": "Türkiye&#039;de Yönetim Ortamı", "kredi": 3},
    {"kod": "MGMT410", "ad": "Kurumsal Yönetim ve Sosyal Sorumluluk", "kredi": 3},
    {"kod": "MGMT411", "ad": "Çevik Proje Yönetimi", "kredi": 3},
    {"kod": "MGMT412", "ad": "Sosyal İnovasyon ve Girişimcilik", "kredi": 3},
    {"kod": "MGMT413", "ad": "Stratejik Inovasyon", "kredi": 3},
    {"kod": "MGMT414", "ad": "Müzakere Becerileri", "kredi": 3},
    {"kod": "MGMT415", "ad": "Girişimcilik ve Teknolojik Ticaretleştirme", "kredi": 3},
    {"kod": "MGMT417", "ad": "Strateji Uygulama", "kredi": 3},
    {"kod": "MGMT418", "ad": "Aile İşletmeleri Yönetiminin Temelleri", "kredi": 3},
    {"kod": "MGMT419", "ad": "Aile İşletmelerinde Yönetimin Devir edilmesi ve Süreklilik", "kredi": 3},
    {"kod": "MGMT421", "ad": "Teknoloji Farkındalığı ve Teknoloji Trendlerinin İş Hayatı ve Süreçlerine Etkileri", "kredi": 3},
    {"kod": "MGMT423", "ad": "Girişimcilik Finansmanı", "kredi": 3},
    {"kod": "MGMT424", "ad": "Sürdürülebilirliğin Liderliği", "kredi": 3},
    {"kod": "MGMT425", "ad": "Çağdaş Sanat Piyasası ve Girişimcilik", "kredi": 3},
    {"kod": "MGMT426", "ad": "Yapay Zekâ ve Yeni Teknolojilerin Stratejik  Yönetimi", "kredi": 3},
    {"kod": "MGMT491", "ad": "Kariyer ve Profesyonel Gelişim Dersi", "kredi": 1},
    {"kod": "MGMT492", "ad": "Uygulama Proje ile Öğrenim", "kredi": 3},
    {"kod": "MGMT495", "ad": "Girişimci Becerileri Çalıştayları I", "kredi": 1},
    {"kod": "MGMT496", "ad": "Girişimci Becerileri Çalıştayları II", "kredi": 1},
    {"kod": "MKTG301", "ad": "Pazarlamaya Giriş", "kredi": 3},
    {"kod": "MKTG401", "ad": "Pazarlama Araştırmaları", "kredi": 3},
    {"kod": "MKTG402", "ad": "Tüketici Davranışları", "kredi": 3},
    {"kod": "MKTG404", "ad": "Dijital Pazarlama", "kredi": 3},
    {"kod": "MKTG405", "ad": "Pazarlama Stratejisi", "kredi": 3},
    {"kod": "MKTG406", "ad": "Marka Yönetimi", "kredi": 3},
    {"kod": "MKTG407", "ad": "Satış Yönetimi", "kredi": 3},
    {"kod": "MKTG409", "ad": "Pazarlamada Fiyatlandırma", "kredi": 3},
    {"kod": "MKTG410", "ad": "Sosyal Medya Pazarlaması", "kredi": 3},
    {"kod": "MKTG411", "ad": "Reklam ve Tanıtım", "kredi": 3},
    {"kod": "MKTG412", "ad": "Pazarlama Kanalları Yonetimi ve Perakendecilik", "kredi": 3},
    {"kod": "MKTG413", "ad": "Tüketiciler ve Toplum İçin Yapay Zeka", "kredi": 3},
    {"kod": "MKTG414", "ad": "Pazarlama Analitiği", "kredi": 3},
    {"kod": "NS200", "ad": "Einstein&#039;ın Görelilik Teorisi", "kredi": 3},
    {"kod": "NS201", "ad": "Canlılar Dünyası", "kredi": 3},
    {"kod": "NS206", "ad": "Evrende Neler Var?: Samanyolu&#039;nun İçinde", "kredi": 3},
    {"kod": "NS207", "ad": "Organik Kimya", "kredi": 4},
    {"kod": "NS208", "ad": "Genel Biyoteknoloji", "kredi": 3},
    {"kod": "NS209", "ad": "Evrende Neler Var? &quot;Samanyolu&#039;nun Ötesinde&quot;", "kredi": 3},
    {"kod": "NS214", "ad": "Salınımlar, Dalgalar ve Optik", "kredi": 3},
    {"kod": "NS216", "ad": "Dünya Üzerinde Yaşam", "kredi": 3},
    {"kod": "NS218", "ad": "Nanobilimin Temelleri", "kredi": 3},
    {"kod": "OPIM301", "ad": "İşletme Operasyonları Yönetimi", "kredi": 3},
    {"kod": "OPIM302", "ad": "Yönetim Bilişim Sistemleri", "kredi": 3},
    {"kod": "OPIM390", "ad": "İş Analitiğine Giriş", "kredi": 3},
    {"kod": "OPIM401", "ad": "Tedarik Zinciri Yönetimi", "kredi": 3},
    {"kod": "OPIM402", "ad": "İş Analitiğinde Optimizasyon Modellemesi", "kredi": 3},
    {"kod": "OPIM404", "ad": "İş Süreçleri Analiz ve Tasarımı", "kredi": 3},
    {"kod": "OPIM407", "ad": "Uygulamalı İş Analitiği", "kredi": 3},
    {"kod": "OPIM408", "ad": "Perakende Operasyonları ve Analitiği", "kredi": 3},
    {"kod": "OPIM409", "ad": "Proje Yönetimi", "kredi": 3},
    {"kod": "OPIM410", "ad": "Belirsizlik Altında Karar Verme", "kredi": 3},
    {"kod": "OPIM412", "ad": "Stratejik Satınalma", "kredi": 3},
    {"kod": "OPIM413", "ad": "İş Dünyasında Yapay Zekâ", "kredi": 3},
    {"kod": "ORG301", "ad": "Örgütler ve Örgütlenme", "kredi": 3},
    {"kod": "ORG302", "ad": "Örgütsel Davranış", "kredi": 3},
    {"kod": "ORG401", "ad": "İnsan Kaynakları Yönetimi", "kredi": 3},
    {"kod": "ORG403", "ad": "Kültürlerarası Yönetim", "kredi": 3},
    {"kod": "ORG404", "ad": "Yaratıcılık ve İnovasyon Yönetimi", "kredi": 3},
    {"kod": "ORG405", "ad": "İnsan Kaynakları Analitiği", "kredi": 3},
    {"kod": "PHIL202", "ad": "Felsefenin Problemleri", "kredi": 3},
    {"kod": "PHIL300", "ad": "Bilim Felsefesi", "kredi": 3},
    {"kod": "PHIL301", "ad": "Sosyal Bilimler Felsefesi", "kredi": 3},
    {"kod": "PHIL310", "ad": "Zihin Felsefesi", "kredi": 3},
    {"kod": "PHIL321", "ad": "Sembolik Mantık", "kredi": 3},
    {"kod": "PHIL322", "ad": "Sanat Felsefesi", "kredi": 3},
    {"kod": "PHIL370", "ad": "Yapay Zeka Felsefesi", "kredi": 3},
    {"kod": "PHIL399", "ad": "Serbest Çalışma", "kredi": 3},
    {"kod": "PHIL401", "ad": "Epistemoloji", "kredi": 3},
    {"kod": "PHIL450", "ad": "Bilim ve Toplum", "kredi": 3},
    {"kod": "PHIL460", "ad": "Çevre Etiği ve Sürdürülebilirlik", "kredi": 3},
    {"kod": "PHYS113", "ad": "Doğa Bilimleri ve Mühendislik için Temel Fizik Kavramları", "kredi": 3},
    {"kod": "PHYS211", "ad": "Modern Fizik", "kredi": 3},
    {"kod": "PHYS302", "ad": "Katıhal Fiziği", "kredi": 3},
    {"kod": "PHYS303", "ad": "Kuantum Mekaniği I", "kredi": 3},
    {"kod": "PHYS304", "ad": "Kuantum Mekaniği II", "kredi": 3},
    {"kod": "PHYS401", "ad": "Klasik Mekanik", "kredi": 3},
    {"kod": "PHYS411", "ad": "Elektromanyetik Teori I", "kredi": 3},
    {"kod": "PHYS412", "ad": "İstatistik Mekanik", "kredi": 3},
    {"kod": "PHYS484", "ad": "Kuvantum Hesaplama ve Kuvantum Bilişi", "kredi": 3},
    {"kod": "POLS250", "ad": "Karşılaştırmalı Siyaset", "kredi": 3},
    {"kod": "POLS251", "ad": "Sınırlar, Vatandaşlar, Göçmeler, Mülteciler", "kredi": 3},
    {"kod": "POLS301", "ad": "Siyasal Kuram I", "kredi": 3},
    {"kod": "POLS302", "ad": "Siyaset Felsefesinde Sorular ve Kavramlar", "kredi": 3},
    {"kod": "POLS303", "ad": "Seçimler ve Siyasal Katılım", "kredi": 3},
    {"kod": "POLS305", "ad": "Modern Türkiye&#039;de Siyasal İdeolojiler", "kredi": 3},
    {"kod": "POLS307", "ad": "Kalkınma Siyasetleri", "kredi": 3},
    {"kod": "POLS351", "ad": "Siyasal Değişimin Dinamikleri", "kredi": 3},
    {"kod": "POLS352", "ad": "Türkiye&#039;de Siyasal Hayat I", "kredi": 3},
    {"kod": "POLS353", "ad": "Türkiye&#039;de Siyasal Hayat II", "kredi": 3},
    {"kod": "POLS354", "ad": "Göç Siyaseti", "kredi": 3},
    {"kod": "POLS364", "ad": "Anayasa Hukuku", "kredi": 3},
    {"kod": "POLS365", "ad": "Hukuk ve Siyaset", "kredi": 3},
    {"kod": "POLS366", "ad": "Siyaset Bilimi ve Uluslararasi Iliskiler: Seçilmis Konular", "kredi": 3},
    {"kod": "POLS392", "ad": "Modern Diktatörlük ile Türkiye&#039;de Tek Parti  Dönemi ve Siyasal Sistemi (1925-1945)", "kredi": 3},
    {"kod": "POLS393", "ad": "Türkiye&#039;deki Siyasi Partiler", "kredi": 3},
    {"kod": "POLS399", "ad": "Serbest Çalışma", "kredi": 3},
    {"kod": "POLS400", "ad": "Eski Çağ, Orta Çağ ve Erken Siyasal Kuram", "kredi": 3},
    {"kod": "POLS403", "ad": "Siyaset Psikolojisinin Temelleri", "kredi": 3},
    {"kod": "POLS404", "ad": "Karşılaştırmalı Parti Sistemleri ve Seçmen Davranışı", "kredi": 3},
    {"kod": "POLS405", "ad": "Siyasal Düşünce: Konular, Kavramlar, Tartışmalar", "kredi": 3},
    {"kod": "POLS408", "ad": "İslam Dünyasında Din ve Siyaset", "kredi": 3},
    {"kod": "POLS421", "ad": "Modernite: Kavram, Perspektifler ve Sorunlar", "kredi": 3},
    {"kod": "POLS422", "ad": "Siyaset ve Kültür", "kredi": 3},
    {"kod": "POLS434", "ad": "Siyasal Analiz ve Formel Modelleme I", "kredi": 3},
    {"kod": "POLS446", "ad": "Latin Amerika Siyasal Hayatı", "kredi": 3},
    {"kod": "POLS448", "ad": "Ortadoğu&#039;da Uyuşmazlık", "kredi": 3},
    {"kod": "POLS455", "ad": "Demokrasinin Yükselişi ve Çöküşü", "kredi": 3},
    {"kod": "POLS457", "ad": "Otoriter Rejimlerde Siyaset", "kredi": 3},
    {"kod": "POLS473", "ad": "Siyasal Kuram II", "kredi": 3},
    {"kod": "POLS483", "ad": "Etnisite ve Milliyetçilik", "kredi": 3},
    {"kod": "POLS491", "ad": "Avrupa Siyaseti", "kredi": 3},
    {"kod": "POLS492", "ad": "Avrupa Birliği:Politikalar, Siyasalar ve Yönetim", "kredi": 3},
    {"kod": "POLS493", "ad": "Karşılaştırmalı Yerel Yönetim", "kredi": 3},
    {"kod": "POLS495", "ad": "Ortadoğu&#039;da Siyasal Hayat", "kredi": 3},
    {"kod": "PROJ102", "ad": "Proje Dersi", "kredi": 3},
    {"kod": "PROJ301", "ad": "Güdümlü Proje I", "kredi": 1},
    {"kod": "PROJ401", "ad": "Güdümlü Proje II", "kredi": 2},
    {"kod": "PSIR311", "ad": "Siyaset Bilimi ve Uluslararası İlişkiler  için Araştırma Teknikleri I", "kredi": 3},
    {"kod": "PSIR401", "ad": "Siyaset Bilimi ve Uluslararası İlişkiler için Araştırma Teknikleri II", "kredi": 3},
    {"kod": "PSY202", "ad": "Psikolojide Araştırma Metodları ve İstatistik I", "kredi": 3},
    {"kod": "PSY203", "ad": "Stres ve Esenlik", "kredi": 3},
    {"kod": "PSY303", "ad": "Modern Psikolojinin Oluşumu", "kredi": 3},
    {"kod": "PSY304", "ad": "Psikolojide Araştırma Metodları ve İstatistik II", "kredi": 3},
    {"kod": "PSY305", "ad": "Deneysel Psikoloji", "kredi": 3},
    {"kod": "PSY306", "ad": "Ölçme ve Değerlendirme", "kredi": 3},
    {"kod": "PSY310", "ad": "Bilişsel Süreçler", "kredi": 3},
    {"kod": "PSY311", "ad": "Duygusal Süreçler", "kredi": 3},
    {"kod": "PSY312", "ad": "Duyumsama ve Algı", "kredi": 3},
    {"kod": "PSY314", "ad": "Dil", "kredi": 3},
    {"kod": "PSY315", "ad": "Bellek", "kredi": 3},
    {"kod": "PSY316", "ad": "Dikkat", "kredi": 3},
    {"kod": "PSY317", "ad": "Öğrenme", "kredi": 3},
    {"kod": "PSY320", "ad": "Gelişim Psikolojisi", "kredi": 3},
    {"kod": "PSY322", "ad": "Yaşam Boyu Psikolojik Etkiler", "kredi": 3},
    {"kod": "PSY323", "ad": "İnsanlarda Duygusal Bağlar", "kredi": 3},
    {"kod": "PSY325", "ad": "Bebeklikte Gelişim", "kredi": 3},
    {"kod": "PSY340", "ad": "Sosyal Psikoloji", "kredi": 3},
    {"kod": "PSY341", "ad": "Uygulamalı Sosyal Psikoloji", "kredi": 3},
    {"kod": "PSY343", "ad": "Kişilerarası İlişkiler Araştırmaları", "kredi": 3},
    {"kod": "PSY344", "ad": "Grup Süreçleri", "kredi": 3},
    {"kod": "PSY350", "ad": "Sinirbilime Giriş", "kredi": 3},
    {"kod": "PSY360", "ad": "Anormal Davranışlar", "kredi": 3},
    {"kod": "PSY361", "ad": "Kişilik", "kredi": 3},
    {"kod": "PSY362", "ad": "Psikolojide Klinik Yaklaşımlar", "kredi": 3},
    {"kod": "PSY363", "ad": "Bireysel Farklılıklar", "kredi": 3},
    {"kod": "PSY364", "ad": "Klinik Görüşme", "kredi": 3},
    {"kod": "PSY366", "ad": "Çocuk ve Ergen Psikopatolojisi", "kredi": 3},
    {"kod": "PSY368", "ad": "Ergen Gelişimi ve Ruh Sağlığı", "kredi": 3},
    {"kod": "PSY398", "ad": "Serbest Çalışma I", "kredi": 3},
    {"kod": "PSY399", "ad": "Serbest Çalışma II", "kredi": 3},
    {"kod": "PSY403", "ad": "Psikolijide İleri Düzey Araştırma", "kredi": 3},
    {"kod": "PSY407", "ad": "EEG Yöntem ve Analizleri", "kredi": 3},
    {"kod": "PSY410", "ad": "Sosyal&amp;Bilişsel Psikolojide Eleştirel Yaklaşımlar", "kredi": 3},
    {"kod": "PSY411", "ad": "Biliş, Algı ve Psikopatoloji", "kredi": 3},
    {"kod": "PSY412", "ad": "Görsel Biliş.", "kredi": 3},
    {"kod": "PSY414", "ad": "Dil ve İletişimde Seçme Konular", "kredi": 3},
    {"kod": "PSY415", "ad": "Bellek ve Dikkat Semineri", "kredi": 3},
    {"kod": "PSY416", "ad": "Kültür ve Bilişsel Süreçler", "kredi": 3},
    {"kod": "PSY418", "ad": "Epizodik Bellekte Seçilmis Konular", "kredi": 3},
    {"kod": "PSY421", "ad": "Bilişsel Gelişim", "kredi": 3},
    {"kod": "PSY422", "ad": "Sosyal Gelişim", "kredi": 3},
    {"kod": "PSY424", "ad": "Bebeklik ve Çocuklukta Dil Gelişimi", "kredi": 3},
    {"kod": "PSY442", "ad": "Sosyal Biliş", "kredi": 3},
    {"kod": "PSY443", "ad": "Benlik", "kredi": 3},
    {"kod": "PSY444", "ad": "Gruplararası İlişkiler", "kredi": 3},
    {"kod": "PSY445", "ad": "Sosyal Psikolojide Seçilmiş  Konular", "kredi": 3},
    {"kod": "PSY450", "ad": "Sinirbilimde Seçilmiş Konular", "kredi": 3},
    {"kod": "PSY452", "ad": "Bilişsel Sinirbilim", "kredi": 3},
    {"kod": "PSY467", "ad": "Temel Psikoloji Biliminden Klinik İçgörüler", "kredi": 3},
    {"kod": "PSY469", "ad": "Bebek Ruh Sağlığının Temelleri", "kredi": 3},
    {"kod": "PSY480", "ad": "Kamu Yararına Psikoloji", "kredi": 3},
    {"kod": "PSY481", "ad": "Uygulamalı Psikolojide Seçilmiş Konular", "kredi": 3},
    {"kod": "SOC201", "ad": "Toplum Kuramı", "kredi": 3},
    {"kod": "SOC301", "ad": "Siyaset Sosyolojisi", "kredi": 3},
    {"kod": "SOC399", "ad": "Sosyoloji Alanında Serbest Çalışma", "kredi": 3},
    {"kod": "SOC408", "ad": "Din ve Siyaset", "kredi": 3},
    {"kod": "SOC420", "ad": "Altyapı ve Hareketlilikler", "kredi": 3},
    {"kod": "SOC425", "ad": "İktidar, Ekonomi ve Toplum Pratiği", "kredi": 3},
    {"kod": "SOC432", "ad": "Cinsellikler, Toplumsallıklar", "kredi": 3},
    {"kod": "SPA110", "ad": "Temel Düzeyde İspanyolca I", "kredi": 3},
    {"kod": "SPA120", "ad": "Temel Düzeyde İspanyolca II", "kredi": 3},
    {"kod": "SPS201", "ad": "Sosyal Bilimlerde Bilimsel Araştırma ve Istatistiki Düşüncenin Temelleri", "kredi": 3},
    {"kod": "SPS374", "ad": "Küresel Çevre Sorunları", "kredi": 3},
    {"kod": "SPS384", "ad": "İklim Değişikliği ve Çevre Politikaları", "kredi": 3},
    {"kod": "SPS394", "ad": "Politik Ekoloji ve Toplum", "kredi": 3},
    {"kod": "SPS404", "ad": "Küresel Sorunlar: Tarihsel Bir Perspektif", "kredi": 3},
    {"kod": "TS320", "ad": "Dijital Beşeri Bilimler", "kredi": 3},
    {"kod": "TUR101", "ad": "Temel Düzeyde Türkçe I", "kredi": 3},
    {"kod": "TUR102", "ad": "Temel Düzeyde Türkçe II", "kredi": 3},
    {"kod": "TUR201", "ad": "Orta Düzeyde Türkçe I", "kredi": 3},
    {"kod": "VA201", "ad": "Görsel Dil I", "kredi": 4},
    {"kod": "VA202", "ad": "Görsel Dil II", "kredi": 4},
    {"kod": "VA203", "ad": "Çizim Dili I", "kredi": 4},
    {"kod": "VA204", "ad": "Çizim Dili II", "kredi": 3},
    {"kod": "VA234", "ad": "Tipografik Tasarım", "kredi": 3},
    {"kod": "VA267", "ad": "Entegre Endüstriyel Tasarım ve İnovasyon Stüdyosu", "kredi": 3},
    {"kod": "VA301", "ad": "Sanat Atölyesi I", "kredi": 3},
    {"kod": "VA302", "ad": "Sanat Atölyesi II", "kredi": 3},
    {"kod": "VA303", "ad": "Tasarım Atölyesi I", "kredi": 3},
    {"kod": "VA304", "ad": "Tasarım Atölyesi II", "kredi": 3},
    {"kod": "VA310", "ad": "Mültimedyaya Giris", "kredi": 3},
    {"kod": "VA311", "ad": "Kentte Sanat ve Tasarim Pratikleri", "kredi": 3},
    {"kod": "VA312", "ad": "Görsel İletişim Tarihi", "kredi": 3},
    {"kod": "VA315", "ad": "Görsel Kültür", "kredi": 3},
    {"kod": "VA323", "ad": "Modelden Çizim", "kredi": 3},
    {"kod": "VA324", "ad": "İleri Çizim Etütleri", "kredi": 3},
    {"kod": "VA325", "ad": "Arayüz Tasarımı", "kredi": 3},
    {"kod": "VA329", "ad": "Fotoğraf ve Anlatım", "kredi": 3},
    {"kod": "VA331", "ad": "İletişim İllüstrasyonu", "kredi": 3},
    {"kod": "VA333", "ad": "Web Siteleri için İçerik ve Tasarım", "kredi": 3},
    {"kod": "VA335", "ad": "Ses ve Görüntü", "kredi": 3},
    {"kod": "VA345", "ad": "Yaratıcı Kodlama", "kredi": 3},
    {"kod": "VA399", "ad": "Serbest Çalışma", "kredi": 3},
    {"kod": "VA401", "ad": "Sanat Atölyesi III", "kredi": 4},
    {"kod": "VA402", "ad": "Sanat Atölyesi IV", "kredi": 4},
    {"kod": "VA403", "ad": "Tasarım Atölyesi III", "kredi": 4},
    {"kod": "VA404", "ad": "Tasarım Atölyesi IV", "kredi": 4},
    {"kod": "VA420", "ad": "Çağdaş Sanatta Kavramlar ve Tartışmalar", "kredi": 3},
    {"kod": "VA423", "ad": "Sanat, Kültür, Teknoloji", "kredi": 3},
    {"kod": "VA424", "ad": "Tipografi&#039;de ileri Düzey Konular", "kredi": 3},
    {"kod": "VA430", "ad": "Sanat Çözümlemeleri: Kuram ve Eleştiri", "kredi": 3},
    {"kod": "VA431", "ad": "Videografi ve Kurgu Yapımı", "kredi": 3},
    {"kod": "VA433", "ad": "3D Modelleme", "kredi": 3},
    {"kod": "VA434", "ad": "3D Animasyon", "kredi": 3},
    {"kod": "VA437", "ad": "Deneysel Film ve Video", "kredi": 3},
    {"kod": "VA439", "ad": "Bilgi Görselleştirme", "kredi": 3},
    {"kod": "VA440", "ad": "Hareketli Grafikler ve Sanat", "kredi": 3},
    {"kod": "VA450", "ad": "Üç Boyutlu Mekanda Yapı / Bozum", "kredi": 3},
    {"kod": "VA453", "ad": "Tasarımsal Düşünme", "kredi": 3},
    {"kod": "VA455", "ad": "Fiziksel Etkileşim", "kredi": 3},
    {"kod": "VA465", "ad": "Yapay Zeka ve Yaratıcılık", "kredi": 3},
    {"kod": "VA490", "ad": "Tasarımcı olarak Meslek Pratiği", "kredi": 3},
]

DERS_KREDILERI = {d["kod"]: d["kredi"] for d in DERSLER}

HARF_KATSAYI = {
    "A": 4.0, "A-": 3.7,
    "B+": 3.3, "B": 3.0, "B-": 2.7,
    "C+": 2.3, "C": 2.0, "C-": 1.7,
    "D+": 1.3, "D": 1.0,
    "F": 0.0,
}

# --- HARF NOTU BAREMLERİ (ders bazlı sınav hesaplaması için) ---
def harf_notu_hesapla(ders, puan):
    puan = round(puan, 2)
    if ders == "NS101":
        if puan >= 90: return "A"
        if puan >= 85: return "A-"
        if puan >= 80: return "B+"
        if puan >= 75: return "B"
        if puan >= 70: return "B-"
        if puan >= 65: return "C+"
        if puan >= 60: return "C"
        if puan >= 55: return "C-"
        if puan >= 50: return "D+"
        if puan >= 45: return "D"
        return "F"
    elif ders == "HIST191":
        if puan >= 89.45: return "A"
        if puan >= 85.45: return "A-"
        if puan >= 81.45: return "B+"
        if puan >= 77.45: return "B"
        if puan >= 73.45: return "B-"
        if puan >= 69.45: return "C+"
        if puan >= 65.45: return "C"
        if puan >= 61.45: return "C-"
        if puan >= 57.45: return "D+"
        if puan >= 53.45: return "D"
        return "F"
    elif ders == "HIST192":
        if puan >= 89.45: return "A"
        if puan >= 85.45: return "A-"
        if puan >= 81.45: return "B+"
        if puan >= 77.45: return "B"
        if puan >= 73.45: return "B-"
        if puan >= 69.45: return "C+"
        if puan >= 65.45: return "C"
        if puan >= 61.45: return "C-"
        if puan >= 57.45: return "D+"
        if puan >= 53.45: return "D"
        return "F"
    elif ders == "NS102":
        if puan >= 90: return "A"
        if puan >= 85: return "A-"
        if puan >= 80: return "B+"
        if puan >= 75: return "B"
        if puan >= 70: return "B-"
        if puan >= 65: return "C+"
        if puan >= 60: return "C"
        if puan >= 55: return "C-"
        if puan >= 50: return "D+"
        if puan >= 45: return "D"
        return "F"
    else:
        if puan >= 90: return "A"
        if puan >= 86: return "A-"
        if puan >= 82: return "B+"
        if puan >= 78: return "B"
        if puan >= 74: return "B-"
        if puan >= 70: return "C+"
        if puan >= 66: return "C"
        if puan >= 62: return "C-"
        if puan >= 58: return "D+"
        if puan >= 54: return "D"
        return "F"


# --- FORM OKUMA / DOĞRULAMA YARDIMCILARI ---
def form_float(alan):
    """Formdan sayısal bir alan okur, boş/geçersizse anlaşılır bir hata fırlatır."""
    ham = request.form.get(alan, '').strip()
    if ham == '':
        raise ValueError(f"'{alan}' alanı boş bırakılamaz.")
    try:
        return float(ham)
    except ValueError:
        raise ValueError(f"'{alan}' alanına geçerli bir sayı gir.")


def form_float_opsiyonel(alan, varsayilan=0.0):
    """Zorunlu olmayan sayısal alanlar için: boşsa varsayılanı döner."""
    ham = request.form.get(alan, '').strip()
    if ham == '':
        return varsayilan
    try:
        return float(ham)
    except ValueError:
        raise ValueError(f"'{alan}' alanına geçerli bir sayı gir.")


def sinirla(deger, en_yuksek=None, en_dusuk=0.0):
    """Bir notun mantıksız (negatif ya da ilan edilen üst sınırın üstünde) olmasını engeller."""
    if en_yuksek is not None:
        deger = min(deger, en_yuksek)
    return max(deger, en_dusuk)


def yari_yukari_yuvarla(deger):
    """NS102 syllabus'undaki kural: ondalık kısmı .5 ve üzeriyse bir üst tam sayıya yuvarlanır."""
    return int(Decimal(str(deger)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def hesaplama_hatasi_yakala(view):
    """Eksik/geçersiz form girdilerini 500'e düşürmek yerine anlaşılır bir hata sayfasına yönlendirir."""
    @wraps(view)
    def sarmalayici(*args, **kwargs):
        try:
            return view(*args, **kwargs)
        except (ValueError, KeyError) as hata:
            mesaj = str(hata) if isinstance(hata, ValueError) and str(hata) else \
                "Formu eksiksiz doldurduğundan ve tüm alanlara geçerli sayılar girdiğinden emin ol."
            return render_template(
                'hata.html', kod=400, mesaj=mesaj, geri_link=request.referrer or '/'
            ), 400
    return sarmalayici


@app.route('/')
def ana_sayfa(): return render_template('index.html')

@app.route('/ders-sec')
def ders_sec(): return render_template('ders_sec.html')

@app.route('/gpa')
def gpa_sayfasi():
    return render_template('gpa.html', dersler=DERSLER, harfler=HARF_KATSAYI)

@app.route('/hesapla-gpa', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_gpa():
    try:
        sayi = int(request.form.get('ders_sayisi', 0))
    except ValueError:
        raise ValueError("Ders sayısı geçerli bir tam sayı olmalı.")
    if sayi < 1 or sayi > 60:
        raise ValueError("Ders sayısı 1 ile 60 arasında olmalı.")

    toplam_puan = 0
    toplam_kredi = 0
    detay = []

    for i in range(1, sayi + 1):
        kod = request.form.get(f'ders_kod_{i}')
        harf = request.form.get(f'ders_harf_{i}')
        if kod and harf and kod in DERS_KREDILERI and harf in HARF_KATSAYI:
            kredi = DERS_KREDILERI[kod]
            katsayi = HARF_KATSAYI[harf]
            toplam_puan += katsayi * kredi
            toplam_kredi += kredi
            detay.append({"ders": kod, "harf": harf, "kredi": kredi, "katsayi": katsayi})

    if toplam_kredi == 0:
        return render_template('gpa_sonuc.html', hata=True)

    donem_gpa = round(toplam_puan / toplam_kredi, 2)

    kumulatif_gpa = None
    eski_cgpa_raw = request.form.get('eski_cgpa')
    eski_kredi_raw = request.form.get('eski_kredi')

    if eski_cgpa_raw and eski_kredi_raw:
        try:
            eski_cgpa = float(eski_cgpa_raw)
            eski_kredi = float(eski_kredi_raw)
            if eski_kredi > 0:
                yeni_toplam_puan = (eski_cgpa * eski_kredi) + toplam_puan
                yeni_toplam_kredi = eski_kredi + toplam_kredi
                kumulatif_gpa = round(yeni_toplam_puan / yeni_toplam_kredi, 2)
        except ValueError:
            pass

    return render_template(
        'gpa_sonuc.html', hata=False,
        gpa=donem_gpa, toplam_kredi=toplam_kredi, detay=detay,
        kumulatif_gpa=kumulatif_gpa
    )

@app.route('/syllabus', methods=['GET'])
def syllabus():
    ders = request.args.get('ders')
    if ders == "SPS101": return render_template('sps101.html')
    if ders == "NS101": return render_template('ns101.html')
    if ders == "HIST191": return render_template('hist191.html')
    if ders == "IF100": return render_template('if100.html')
    if ders == "TLL101": return render_template('tll101.html')
    if ders == "MATH101": return render_template('math101.html')
    if ders == "MATH102": return render_template('math102.html')
    if ders == "HIST192": return render_template('hist192.html')
    if ders == "SPS102": return render_template('sps102.html')
    if ders == "TLL102": return render_template('tll102.html')
    if ders == "NS102": return render_template('ns102.html')
    return render_template('yapim_asamasinda.html', ad=ders or "Bu ders", geri_link='/ders-sec')

@app.route('/hesapla-sps101', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_sps101():
    mt1 = sinirla(form_float('mt1'), en_yuksek=100)
    mt2 = sinirla(form_float('mt2'), en_yuksek=100)
    gs = sinirla(form_float('gs'), en_yuksek=15)
    rp = sinirla(form_float('rp'), en_yuksek=15)
    gts = [sinirla(form_float(f'gt{i}'), en_yuksek=4) for i in range(1, 6)]
    bonus = (
        sinirla(form_float('bonus_q1'), en_yuksek=3) +
        sinirla(form_float('bonus_q2'), en_yuksek=3) +
        sinirla(form_float('bonus_ic'), en_yuksek=2)
    )
    toplam = (mt1 / 4.0) + (mt2 / 4.0) + gs + rp + sum(gts) + bonus
    return render_template('sonuc.html', puan=round(toplam, 2), harf_notu=harf_notu_hesapla("SPS101", toplam))

@app.route('/hesapla-ns101', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_ns101():
    mt = sinirla(form_float('mt1'), en_yuksek=100)
    fin = sinirla(form_float('final'), en_yuksek=100)
    sinav_puan = ((mt + fin) / 2) * 0.65
    vl = sinirla(form_float('vl'), en_yuksek=10)
    ale = sinirla(form_float('ale'), en_yuksek=10)
    quizler = sorted(sinirla(form_float(f'q{i}'), en_yuksek=10) for i in range(1, 7))
    rec_puan = sum(quizler[3:]) / 3
    hws = sorted(sinirla(form_float(f'h{i}'), en_yuksek=5) for i in range(1, 7))
    hw_puan = (sum(hws[3:]) / 3) * 0.5
    toplam = sinav_puan + vl + ale + rec_puan + hw_puan
    return render_template('sonuc.html', puan=round(toplam, 2), harf_notu=harf_notu_hesapla("NS101", toplam))

@app.route('/hesapla-hist191', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_hist191():
    mt = sinirla(form_float('mt'), en_yuksek=100)
    fin = sinirla(form_float('final'), en_yuksek=100)
    q1 = sinirla(form_float('q1'), en_yuksek=10)
    q2 = sinirla(form_float('q2'), en_yuksek=10)
    bonus = sinirla(form_float_opsiyonel('bonus'), en_yuksek=5)

    mt_puan = (mt / 100) * 40
    fin_puan = (fin / 100) * 40

    toplam = min(mt_puan + fin_puan + q1 + q2 + bonus, 100)

    return render_template('sonuc.html', puan=round(toplam, 2), harf_notu=harf_notu_hesapla("HIST191", toplam))

@app.route('/hesapla-if100', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_if100():
    mt = sinirla(form_float('mt'), en_yuksek=100)
    fin = sinirla(form_float('final'), en_yuksek=100)
    quiz = sinirla(form_float('quiz'), en_yuksek=100)
    devam = sinirla(form_float('devam'), en_yuksek=100)

    mt_puan = (mt / 100) * 41
    fin_puan = (fin / 100) * 43
    quiz_puan = (quiz / 100) * 16

    toplam = round(mt_puan + fin_puan + quiz_puan, 2)

    if devam >= 70:
        devam_uyarisi = "devam oranın %70 ve üzerinde olduğu için harf notunda bir ceza yok."
    elif devam >= 60:
        devam_uyarisi = "devam oranın %60-70 arasında olduğu için harf notundan 1 basamak düşülür."
    elif devam >= 50:
        devam_uyarisi = "devam oranın %50-60 arasında olduğu için harf notundan 2 basamak düşülür."
    elif devam >= 40:
        devam_uyarisi = "devam oranın %40-50 arasında olduğu için harf notundan 3 basamak düşülür."
    elif devam >= 30:
        devam_uyarisi = "devam oranın %30-40 arasında olduğu için harf notundan 4 basamak düşülür."
    else:
        devam_uyarisi = "devam oranın %30'un altında olduğu için harf notundan 5 basamak düşülür."

    uyari = (
        "📋 Take-Home Exercise (THE) ortalaman en az 50 olmalı, aksi halde dersten kalırsın "
        "(bu ortalama yukarıdaki puana dahil edilmez, sadece geçme şartı). "
        f"Ayrıca {devam_uyarisi} (Bu ceza harf notuna uygulanır, yukarıdaki ham puana yansımaz.)"
    )

    return render_template('sonuc.html', puan=toplam, harf_notu=None, cizgi_notu=True, uyari_metni=uyari)

@app.route('/hesapla-tll101', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_tll101():
    katilim = sinirla(form_float('katilim'), en_yuksek=25)
    mt_puan = sinirla(form_float('mt'), en_yuksek=20)
    fin_puan = sinirla(form_float('final'), en_yuksek=30)
    tez = sinirla(form_float('tez'), en_yuksek=3)

    kisa_quizler = sorted(
        (sinirla(form_float(f'kq{i}'), en_yuksek=3) for i in range(1, 6)), reverse=True
    )
    kisa_quiz_puan = sum(kisa_quizler[:4])

    uzun_quizler = [sinirla(form_float(f'uq{i}'), en_yuksek=5) for i in range(1, 3)]
    uzun_quiz_puan = sum(uzun_quizler)

    bonus = sinirla(form_float_opsiyonel('bonus'), en_yuksek=3)

    toplam = katilim + mt_puan + fin_puan + tez + kisa_quiz_puan + uzun_quiz_puan + bonus
    toplam = min(round(toplam, 2), 100)

    return render_template('sonuc.html', puan=toplam, harf_notu=harf_notu_hesapla("TLL101", toplam))

@app.route('/hesapla-math101', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_math101():
    mt1 = sinirla(form_float('mt1'), en_yuksek=54)
    mt2 = sinirla(form_float('mt2'), en_yuksek=54)
    fin = sinirla(form_float('final'), en_yuksek=80)

    mt1_puan = mt1 / 2
    mt2_puan = mt2 / 2
    fin_puan = fin / 2

    recitation_katilim = sinirla(form_float('recitation'), en_yuksek=8)
    recitation_puan = (recitation_katilim / 8) * 6

    bonus = sinirla(form_float_opsiyonel('bonus'), en_yuksek=5)

    toplam = round(mt1_puan + mt2_puan + fin_puan + recitation_puan + bonus, 2)

    return render_template('sonuc.html', puan=toplam, harf_notu=None, cizgi_notu=True)

@app.route('/hesapla-math102', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_math102():
    mt1 = sinirla(form_float('mt1'), en_yuksek=54)
    mt2 = sinirla(form_float('mt2'), en_yuksek=54)
    fin = sinirla(form_float('final'), en_yuksek=80)
    recitation = sinirla(form_float('recitation'), en_yuksek=8)
    lecture = sinirla(form_float('lecture'), en_yuksek=5)

    mt1_puan = mt1 / 2
    mt2_puan = mt2 / 2
    fin_puan = fin / 2
    recitation_puan = (recitation / 8) * 6
    lecture_puan = lecture

    toplam = round(mt1_puan + mt2_puan + fin_puan + recitation_puan + lecture_puan, 2)

    return render_template('sonuc.html', puan=toplam, harf_notu=None, cizgi_notu=True)

@app.route('/hesapla-hist192', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_hist192():
    mt = sinirla(form_float('mt'), en_yuksek=100)
    fin = sinirla(form_float('final'), en_yuksek=100)
    q1 = sinirla(form_float('q1'), en_yuksek=10)
    q2 = sinirla(form_float('q2'), en_yuksek=10)
    bonus = sinirla(form_float_opsiyonel('bonus'), en_yuksek=5)

    mt_puan = (mt / 100) * 40
    fin_puan = (fin / 100) * 40

    toplam = min(mt_puan + fin_puan + q1 + q2 + bonus, 100)

    return render_template('sonuc.html', puan=round(toplam, 2), harf_notu=harf_notu_hesapla("HIST192", toplam))

@app.route('/hesapla-sps102', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_sps102():
    mt1 = sinirla(form_float('mt1'), en_yuksek=100)
    mt2 = sinirla(form_float('mt2'), en_yuksek=100)
    rpv = sinirla(form_float('rpv'), en_yuksek=10)
    rpa = sinirla(form_float('rpa'), en_yuksek=20)
    ds = [sinirla(form_float(f'ds{i}'), en_yuksek=4) for i in range(1, 6)]
    bonus_q1 = sinirla(form_float_opsiyonel('bonus_q1'), en_yuksek=3)
    bonus_q2 = sinirla(form_float_opsiyonel('bonus_q2'), en_yuksek=3)
    bonus_ic = sinirla(form_float_opsiyonel('bonus_ic'), en_yuksek=4)

    toplam = (mt1 / 4.0) + (mt2 / 4.0) + rpv + rpa + sum(ds) + bonus_q1 + bonus_q2 + bonus_ic

    return render_template('sonuc.html', puan=round(toplam, 2), harf_notu=harf_notu_hesapla("SPS102", toplam))

@app.route('/hesapla-tll102', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_tll102():
    katilim = sinirla(form_float('katilim'), en_yuksek=25)
    mt_puan = sinirla(form_float('mt'), en_yuksek=20)
    fin_puan = sinirla(form_float('final'), en_yuksek=30)

    kisa_quizler = sorted(
        (sinirla(form_float(f'kq{i}'), en_yuksek=3) for i in range(1, 7)), reverse=True
    )
    kisa_quiz_puan = sum(kisa_quizler[:5])

    uzun_quizler = [sinirla(form_float(f'uq{i}'), en_yuksek=5) for i in range(1, 3)]
    uzun_quiz_puan = sum(uzun_quizler)

    bonus = sinirla(form_float_opsiyonel('bonus'), en_yuksek=3)

    toplam = katilim + mt_puan + fin_puan + kisa_quiz_puan + uzun_quiz_puan + bonus
    toplam = min(round(toplam, 2), 100)

    return render_template('sonuc.html', puan=toplam, harf_notu=harf_notu_hesapla("TLL102", toplam))

@app.route('/hesapla-ns102', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_ns102():
    mt = sinirla(form_float('mt'), en_yuksek=100)
    fin = sinirla(form_float('final'), en_yuksek=100)
    exam_puan = ((mt + fin) / 2) * 0.70

    vl_haftalari = sorted(sinirla(form_float(f'vl{i}'), en_yuksek=100) for i in range(1, 15))
    vl_ortalama = sum(vl_haftalari[3:]) / 11
    vl_puan = (vl_ortalama / 100) * 10

    hw_haftalari = sorted(sinirla(form_float(f'hw{i}'), en_yuksek=100) for i in range(1, 15))
    hw_ortalama = sum(hw_haftalari[3:]) / 11
    hw_puan = (hw_ortalama / 100) * 5

    al_yuzde = sinirla(form_float('al'), en_yuksek=100)
    al_puan = 5 if al_yuzde > 80 else 5 * (al_yuzde / 80)

    rec_yuzde = sinirla(form_float('recitation'), en_yuksek=100)
    rec_puan = 10 if rec_yuzde > 80 else 10 * (rec_yuzde / 80)

    toplam = exam_puan + vl_puan + hw_puan + al_puan + rec_puan
    toplam = yari_yukari_yuvarla(toplam)

    sinav_ortalamasi = (mt + fin) / 2
    if sinav_ortalamasi < 30:
        return render_template(
            'sonuc.html', puan=toplam, harf_notu="F",
            uyari_metni="⚠️ Sınav ortalaman (Midterm+Final)/2 30'un altında olduğu için, toplam puanın ne olursa olsun syllabus kuralı gereği FF alırsın."
        )

    return render_template('sonuc.html', puan=toplam, harf_notu=harf_notu_hesapla("NS102", toplam))

@app.route('/fdy')
def fdy_sayfasi():
    return render_template('fdy.html')

@app.route('/fdy-syllabus', methods=['GET'])
def fdy_syllabus():
    rota = request.args.get('rota')
    if rota == "ROTA1":
        return render_template('fdy_rota1.html')
    if rota == "ROTA3":
        return render_template('fdy_rota3.html')
    if rota == "ROTA4":
        return render_template('fdy_rota4.html')
    return render_template('yapim_asamasinda.html', ad=rota or "Bu rota", geri_link='/fdy')

def _fdy_rota_3_4_puani():
    """Rota 3 ve Rota 4, syllabus'a göre aynı ağırlıklarla değerlendirilir."""
    att1 = sinirla(form_float('att1'), en_yuksek=100)
    att2 = sinirla(form_float('att2'), en_yuksek=100)
    hp1 = sinirla(form_float('hp1'), en_yuksek=100)
    hp2 = sinirla(form_float('hp2'), en_yuksek=100)
    oa = sinirla(form_float('oa'), en_yuksek=100)
    le = sinirla(form_float('le'), en_yuksek=100)
    we = sinirla(form_float('we'), en_yuksek=100)
    lp = sinirla(form_float('lp'), en_yuksek=100)
    mt = sinirla(form_float('mt'), en_yuksek=100)
    fin = sinirla(form_float('final'), en_yuksek=100)

    toplam = (
        att1 * 0.025 + att2 * 0.025 +
        hp1 * 0.025 + hp2 * 0.025 +
        oa * 0.11 + le * 0.07 + we * 0.18 +
        lp * 0.05 + mt * 0.23 + fin * 0.26
    )
    return round(toplam, 2)

@app.route('/hesapla-fdy-rota3', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_fdy_rota3():
    return render_template('sonuc.html', puan=_fdy_rota_3_4_puani(), harf_notu=None, cizgi_notu=False)

@app.route('/hesapla-fdy-rota4', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_fdy_rota4():
    return render_template('sonuc.html', puan=_fdy_rota_3_4_puani(), harf_notu=None, cizgi_notu=False)

@app.route('/hesapla-fdy-rota1', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_fdy_rota1():
    att1 = sinirla(form_float('att1'), en_yuksek=100)
    att2 = sinirla(form_float('att2'), en_yuksek=100)
    hp1 = sinirla(form_float('hp1'), en_yuksek=100)
    hp2 = sinirla(form_float('hp2'), en_yuksek=100)
    oa = sinirla(form_float('oa'), en_yuksek=100)
    le = sinirla(form_float('le'), en_yuksek=100)
    lp = sinirla(form_float('lp'), en_yuksek=100)
    sae1 = sinirla(form_float('sae1'), en_yuksek=100)
    sae2 = sinirla(form_float('sae2'), en_yuksek=100)
    mt = sinirla(form_float('mt'), en_yuksek=100)
    fin = sinirla(form_float('final'), en_yuksek=100)

    toplam = (
        att1 * 0.025 + att2 * 0.025 +
        hp1 * 0.025 + hp2 * 0.025 +
        oa * 0.10 + le * 0.06 + sae1 * 0.08 + sae2 * 0.12 +
        lp * 0.05 + mt * 0.23 + fin * 0.26
    )
    toplam = round(toplam, 2)

    return render_template('sonuc.html', puan=toplam, harf_notu=None, cizgi_notu=False)

@app.route('/gizlilik-politikasi')
def gizlilik():
    return render_template('gizlilik.html')

@app.errorhandler(404)
def sayfa_bulunamadi(e):
    return render_template('hata.html', kod=404, mesaj="Aradığın sayfa bulunamadı."), 404

@app.errorhandler(500)
def sunucu_hatasi(e):
    return render_template('hata.html', kod=500, mesaj="Bir şeyler ters gitti. Girdiğin değerleri kontrol edip tekrar dener misin?"), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
