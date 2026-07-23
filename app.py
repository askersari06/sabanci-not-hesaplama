import os
from functools import wraps
from flask import Flask, render_template, request

app = Flask(__name__)
app.config['GA_MEASUREMENT_ID'] = os.environ.get('GA_MEASUREMENT_ID', '')


@app.context_processor
def inject_ga():
    return {'ga_measurement_id': app.config['GA_MEASUREMENT_ID'] or None}


# --- GPA HESAPLAMA VERİLERİ ---
DERSLER = [
    {"kod": "AL102", "ad": "Academic Literacies", "kredi": 3},
    {"kod": "ACC201", "ad": "Introduction to Financial Accounting and Reporting", "kredi": 3},
    {"kod": "CS201", "ad": "Programming Fundamentals", "kredi": 3},
    {"kod": "CS204", "ad": "Advanced Programming", "kredi": 3},
    {"kod": "CS300", "ad": "Data Structures", "kredi": 3},
    {"kod": "CS301", "ad": "Algorithms", "kredi": 3},
    {"kod": "CS591", "ad": "Directed Research", "kredi": 3},
    {"kod": "CS792", "ad": "Directed Research II", "kredi": 3},
    {"kod": "CS793", "ad": "Directed Research III", "kredi": 3},
    {"kod": "DA519", "ad": "Causal Data Science", "kredi": 3},
    {"kod": "DA521", "ad": "Generative AI Applications with Large Language Models", "kredi": 3},
    {"kod": "DA523", "ad": "AI Ethics and Regulations", "kredi": 3},
    {"kod": "DA525", "ad": "Project Management and Business Communication", "kredi": 3},
    {"kod": "ECON201", "ad": "Games and Strategies", "kredi": 3},
    {"kod": "EE591", "ad": "Directed Research", "kredi": 3},
    {"kod": "ENS203", "ad": "Electronic Circuits I", "kredi": 3},
    {"kod": "ENS205", "ad": "Introduction to Materials Science", "kredi": 3},
    {"kod": "ENS208", "ad": "Introduction to Industrial Engineering", "kredi": 3},
    {"kod": "FIN301", "ad": "Financial Management", "kredi": 3},
    {"kod": "HART234", "ad": "Classical Mythology in Art", "kredi": 3},
    {"kod": "HIST191", "ad": "Principles of Atatürk and the History of the Turkish Revolution I", "kredi": 2},
    {"kod": "HIST192", "ad": "Principles of Atatürk and the History of the Turkish Revolution II", "kredi": 2},
    {"kod": "HUM202", "ad": "Major Works of Western Art", "kredi": 3},
    {"kod": "HUM311", "ad": "Major Works of Literature: The World Before Modernity", "kredi": 3},
    {"kod": "IE303", "ad": "Decision Economics", "kredi": 3},
    {"kod": "IE305", "ad": "Simulation", "kredi": 3},
    {"kod": "IE311", "ad": "Operations Research I", "kredi": 3},
    {"kod": "IE312", "ad": "Operations Research II", "kredi": 3},
    {"kod": "IE405", "ad": "Decision Analysis", "kredi": 3},
    {"kod": "IE791", "ad": "Directed Research I", "kredi": 3},
    {"kod": "IT535", "ad": "Mobile Programming", "kredi": 3},
    {"kod": "IT566", "ad": "IT Governance", "kredi": 3},
    {"kod": "IT580", "ad": "Special Topics in Information Technologies I", "kredi": 3},
    {"kod": "IF100", "ad": "Computational Approaches to Problem Solving", "kredi": 3},
    {"kod": "MGMT402", "ad": "Entrepreneurship", "kredi": 3},
    {"kod": "MGMT499", "ad": "Independent Study", "kredi": 3},
    {"kod": "MFE791", "ad": "Directed Research I", "kredi": 3},
    {"kod": "MFE792", "ad": "Directed Research II", "kredi": 3},
    {"kod": "MATH101", "ad": "Calculus I", "kredi": 3},
    {"kod": "MATH102", "ad": "Calculus II", "kredi": 3},
    {"kod": "MATH201", "ad": "Linear Algebra", "kredi": 3},
    {"kod": "MATH202", "ad": "Differential Equations", "kredi": 3},
    {"kod": "MATH203", "ad": "Introduction to Probability", "kredi": 3},
    {"kod": "MATH204", "ad": "Discrete Mathematics", "kredi": 3},
    {"kod": "MATH306", "ad": "Statistical Modelling", "kredi": 3},
    {"kod": "MATH591", "ad": "Directed Research", "kredi": 3},
    {"kod": "BIO591", "ad": "Directed Research", "kredi": 3},
    {"kod": "NS101", "ad": "Science of Nature I", "kredi": 4},
    {"kod": "NS102", "ad": "Science of Nature II", "kredi": 4},
    {"kod": "PHYS591", "ad": "Directed Research", "kredi": 3},
    {"kod": "PHYS791", "ad": "Directed Research I", "kredi": 3},
    {"kod": "PSY201", "ad": "Mind and Behavior", "kredi": 3},
    {"kod": "SEC511", "ad": "Cyber Security Planning and Management", "kredi": 3},
    {"kod": "SEC512", "ad": "Advanced Malware and Code Analysis", "kredi": 3},
    {"kod": "SPS101", "ad": "Humanity and Society I", "kredi": 3},
    {"kod": "SPS102", "ad": "Humanity and Society II", "kredi": 3},
    {"kod": "SPS303", "ad": "Law and Ethics", "kredi": 3},
    {"kod": "TLL101", "ad": "Turkish Language and Literature I", "kredi": 2},
    {"kod": "TLL102", "ad": "Turkish Language and Literature II", "kredi": 2},
    {"kod": "VA328", "ad": "Digital and Photographic Imaging", "kredi": 3},
    {"kod": "PROJ201", "ad": "Undergraduate Project Course", "kredi": 1},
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
    return render_template('yapim_asamasinda.html', ad=ders or "Bu ders", geri_link='/ders-sec')

@app.route('/hesapla-sps101', methods=['POST'])
@hesaplama_hatasi_yakala
def hesapla_sps101():
    mt1 = sinirla(form_float('mt1'), en_yuksek=100)
    mt2 = sinirla(form_float('mt2'), en_yuksek=100)
    gs = sinirla(form_float('gs'))
    rp = sinirla(form_float('rp'))
    gts = [sinirla(form_float(f'gt{i}')) for i in range(1, 7)]
    gts.remove(min(gts))
    bonus = (
        sinirla(form_float('bonus_q1')) +
        sinirla(form_float('bonus_q2')) +
        sinirla(form_float('bonus_ic'))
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
    att = sinirla(form_float('attendance'), en_yuksek=10)

    mt_puan = (mt / 100) * 45
    fin_puan = (fin / 100) * 45
    att_puan = att

    toplam = round(mt_puan + fin_puan + att_puan, 2)

    return render_template('sonuc.html', puan=toplam, harf_notu=None, cizgi_notu=True, bonus_uyari=True)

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
