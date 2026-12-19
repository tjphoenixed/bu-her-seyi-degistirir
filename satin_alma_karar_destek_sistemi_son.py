import streamlit as st

# --------------------------------------------------
# SAYFA VE GÖRSEL TASARIM
# --------------------------------------------------
st.set_page_config(
    page_title="Satın Alma Karar Destek Sistemi",
    layout="centered",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    color: #263238;
}
.stApp {
    background: #F7F1D9;
}
.block-container {
    max-width: 760px;
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}
.hero {
    background: #F2E6BC;
    color: #3B2F1B;
    padding: 1.65rem 1.8rem;
    border: 1px solid #DCCB91;
    border-radius: 22px;
    margin-bottom: 1.2rem;
}
.hero h1 {
    color: #352A19 !important;
    font-weight: 700;
    letter-spacing: -0.04em;
    margin: 0;
}
.hero p, .hero .pill, .hero .pill * {
    color: #49391F !important;
    opacity: 1 !important;
}
.hero p {
    margin: .55rem 0 0;
    font-size: .98rem;
    line-height: 1.55;
}
.pill {
    display: inline-block;
    background: #E8D69F;
    color: #49391F !important;
    border-radius: 999px;
    padding: .3rem .75rem;
    font-size: .75rem;
    font-weight: 700;
    letter-spacing: .04em;
    margin-bottom: .8rem;
}
.question-card {
    background: #FFFFFF;
    border: 1px solid #E2E6E0;
    border-radius: 20px;
    padding: 1.25rem 1.4rem .85rem;
    box-shadow: 0 5px 18px rgba(38, 56, 47, .045);
    margin: .9rem 0 1rem;
}
.question-card h3 {
    color: #26382F !important;
    font-size: 1.22rem;
    line-height: 1.45;
    font-weight: 650;
}
.fact-card {
    background: #E8EDF1;
    border: 1px solid #D6E0E6;
    border-radius: 20px;
    padding: 1.35rem 1.45rem;
    margin: 1rem 0;
    color: #293C48 !important;
}
.fact-card h3 {
    margin: 0 0 .55rem;
    color: #294454 !important;
    font-size: 1.2rem;
}
.fact-card p, .fact-card div {
    color: #40535D !important;
    line-height: 1.65;
}
.result-card {
    background: #F2E9CC;
    border: 1px solid #E4D7AE;
    border-radius: 22px;
    padding: 1.4rem;
    margin: 1rem 0;
    color: #493F2B !important;
}
.result-card, .result-card * {
    color: #493F2B !important;
    opacity: 1 !important;
}
.stCaption, [data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] * {
    color: #4B5C52 !important;
    opacity: 1 !important;
}
div.stButton > button {
    border: 1px solid #D7C58F;
    border-radius: 13px;
    min-height: 3rem;
    font-weight: 650;
    color: #493F2B !important;
    background: #E9D9A8;
    box-shadow: none;
}
div.stButton > button:hover {
    color: #493F2B !important;
    background: #DFCC91;
    border-color: #CDB978;
}
div[role="radiogroup"] {
    gap: .55rem;
}
div[role="radiogroup"] > label {
    background: transparent !important;
    border: 0 !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    padding: .48rem .2rem !important;
    color: #49351F !important;
}
div[role="radiogroup"] > label p,
div[role="radiogroup"] > label span {
    color: #49351F !important;
}
.stProgress > div > div > div > div {
    background: #C5A95D;
}
.small-note {
    color: #64736A !important;
    font-size: .86rem;
}
a {
    color: #496C7B !important;
}
.intro-copy, .intro-copy p,
div[data-testid="stMarkdownContainer"] .intro-copy,
div[data-testid="stMarkdownContainer"] .intro-copy p {
    color: #302719 !important;
    opacity: 1 !important;
    font-weight: 600 !important;
    line-height: 1.7 !important;
}
div[data-testid="stRadio"] label,
div[data-testid="stRadio"] label *,
div[role="radiogroup"] label,
div[role="radiogroup"] label * {
    color: #49351F !important;
    opacity: 1 !important;
}
div[data-testid="stRadio"] label {
    background: transparent !important;
    border: 0 !important;
    box-shadow: none !important;
    color: #49351F !important;
}
div[data-testid="stRadio"] label:has(input:checked) {
    background: transparent !important;
    border: 0 !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="pill">10 SORU · BİLGİLENDİRME NOTLARI</div>
  <h1>Satın Alma Karar Destek Sistemi</h1>
  <p>Giyim alışverişi kararını ihtiyaç, kullanım, bütçe ve ürün bilgileri üzerinden değerlendirin.</p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    "<div class='intro-copy'><p style='color:#302719 !important; opacity:1 !important; "
    "font-weight:600 !important; line-height:1.7;'>"
    "Bu mini karar rehberi; ihtiyacını, kullanım planını, bütçeni ve "
    "ürünün çevresel yönlerini birlikte değerlendirir.</p></div>",
    unsafe_allow_html=True,
)

# --------------------------------------------------
# 10 KİLİT SORU
# Her seçenek 0-4 arasında karar puanı alır.
# --------------------------------------------------
questions = [
    {
        "question": "Bu ürüne gerçekten ihtiyacın var mı?",
        "options": [
            "Evet, somut bir ihtiyacımı karşılayacak.",
            "İhtiyacım olabilir; emin değilim.",
            "Aslında sadece hoşuma gitti.",
            "Hayır, benzerleri zaten işimi görüyor.",
        ],
        "scores": [4, 3, 1, 0],
    },
    {
        "question": "Gardırobunda aynı işi gören benzer bir parça var mı?",
        "options": [
            "Yok; bu parça gerçek bir boşluğu dolduruyor.",
            "Var ama artık işlevini yerine getirmiyor.",
            "Bir tane var ve ara sıra kullanıyorum.",
            "Evet, birden fazla benzerim var.",
        ],
        "scores": [4, 3, 1, 0],
    },
    {
        "question": "Bu ürünü ne zamandır istiyorsun?",
        "options": [
            "Uzun zamandır düşünüyorum.",
            "Birkaç haftadır aklımda.",
            "Birkaç gündür istiyorum.",
            "Az önce gördüm; hemen almak istedim.",
        ],
        "scores": [4, 3, 2, 0],
    },
    {
        "question": "Satın alma isteğinde reklam, sosyal medya veya indirim ne kadar etkili?",
        "options": [
            "Etkili değil; kendi ihtiyacıma göre karar veriyorum.",
            "Biraz etkiliyor ama kararımı belirlemiyor.",
            "Oldukça etkiliyor.",
            "Asıl sebep kampanya veya kaçırma korkusu.",
        ],
        "scores": [4, 3, 1, 0],
    },
    {
        "question": "Bu ürünü kaç farklı kombin ve ortamda kullanabilirsin?",
        "options": [
            "Birçok kombinle, farklı ortamlarda.",
            "Birkaç farklı kombinle.",
            "En fazla bir-iki şekilde.",
            "Yalnızca tek bir özel durumda.",
        ],
        "scores": [4, 3, 1, 0],
    },
    {
        "question": "Ürünü ne kadar süre kullanacağını düşünüyorsun?",
        "options": [
            "Birkaç yıl veya daha uzun.",
            "Bir-üç yıl kadar.",
            "Birkaç ay.",
            "Trend geçince veya hevesim bitince bırakabilirim.",
        ],
        "scores": [4, 3, 1, 0],
    },
    {
        "question": "Ürünün fiyatı bütçene ve sunduğu kaliteye uygun mu?",
        "options": [
            "Evet; fiyatı, kalitesi ve bütçem dengeli.",
            "Biraz pahalı ama bütçemi zorlamıyor.",
            "Bütçemi belirgin biçimde zorlayacak.",
            "Karşılamakta zorlanacağım.",
        ],
        "scores": [4, 3, 1, 0],
    },
    {
        "question": "Satın almadan önce alternatifleri karşılaştırdın mı?",
        "options": [
            "Evet; fiyat, kalite ve kullanım ömrünü karşılaştırdım.",
            "Birkaç alternatife baktım.",
            "Sadece bir-iki ürüne göz attım.",
            "Hayır, ilk gördüğümü almak üzereyim.",
        ],
        "scores": [4, 3, 1, 0],
    },
    {
        "question": "Ürünün kumaşını ve üretim bilgilerini kontrol ettin mi?",
        "options": [
            "Evet; içerik ve üretim bilgilerini inceledim.",
            "Kumaş içeriğine baktım.",
            "Sadece etiketteki temel bilgilere göz attım.",
            "Hayır, bu bilgileri bilmiyorum.",
        ],
        "scores": [4, 3, 2, 0],
    },
    {
        "question": "Yeni satın almak yerine ikinci el, onarım veya takas seçeneği mümkün mü?",
        "options": [
            "Önce bu seçenekleri değerlendirebilirim.",
            "Uygun bir seçenek bulursam tercih ederim.",
            "Baktım ama bana uygun bir alternatif bulamadım.",
            "Bu seçenekleri hiç değerlendirmedim.",
        ],
        "scores": [4, 3, 2, 0],
    },
]

facts = [
    {
        "title": "Tekstil Atığının Küresel Ölçeği",
        "body": "UNEP, her saniye bir çöp kamyonuna eşdeğer miktarda tekstilin yakıldığını veya depolama alanlarına gönderildiğini bildiriyor. Bu gösterge, tekstil atığının yalnızca üretim değil, tüketim sonrası aşamada da önemli bir sorun olduğunu ortaya koyuyor.",
        "source": "UNEP",
        "url": "https://www.unep.org/en/news-and-stories/technical-highlight/sustainable-fashion-take-centre-stage-zero-waste-day",
    },
    {
        "title": "Tekstilde Elyaf Geri Dönüşümünün Sınırlılığı",
        "body": "Ellen MacArthur Foundation'ın raporuna göre, küresel ölçekte giysi üretiminde kullanılan materyallerin yüzde 1'inden azı yeni giysilerin üretiminde yeniden kullanılabilecek elyafa dönüştürülüyor. Bu veri, tekstil ürünlerinin tasarım ve kullanım sonu aşamalarında döngüselliğin önemini gösteriyor.",
        "source": "Ellen MacArthur Foundation",
        "url": "https://content.ellenmacarthurfoundation.org/m/6d5071bb8a5f05a2/original/A-New-Textiles-Economy-Redesigning-fashions-future.pdf",
    },
    {
        "title": "Denim Üretiminde Su Tüketimi",
        "body": "UNEP'e göre bir kot pantolonun üretimi, üretim koşullarına bağlı olarak yaklaşık 3.000–4.000 litre su gerektirebiliyor. Kullanılan su miktarı, üretim yöntemlerine ve tesislerin verimliliğine göre değişebiliyor.",
        "source": "UNEP",
        "url": "https://www.unep.org/en/news-and-stories/story/cleaning-couture-whats-your-jeans",
    },
    {
        "title": "Sentetik Tekstiller ve Mikroplastik Kirliliği",
        "body": "UNEP, tekstil ürünlerinin okyanuslara ulaşan yıllık mikroplastik kirliliğinin yaklaşık yüzde 9'una katkıda bulunduğunu belirtiyor. Sentetik kumaşların yıkanması sırasında açığa çıkan mikro lifler bu kirlilik kaynaklarından biridir.",
        "source": "UNEP",
        "url": "https://www.unep.org/en/news-and-stories/story/putting-brakes-fast-fashion",
    },
    {
        "title": "Giysi Üretimi ile Kullanım Süresi Arasındaki Değişim",
        "body": "Ellen MacArthur Foundation verilerine göre 2000–2015 döneminde küresel giysi üretimi iki katına çıkarken, giysilerin kullanım süresi yüzde 36 azaldı. Bu eğilim, ürünlerin satın alınma sıklığı kadar ne kadar süre kullanıldığının da değerlendirilmesi gerektiğine işaret ediyor.",
        "source": "Ellen MacArthur Foundation / UNEP",
        "url": "https://www.unep.org/en/news-and-stories/technical-highlight/sustainable-fashion-take-centre-stage-zero-waste-day",
    },
    {
        "title": "Tekstil Sektörünün İklim Üzerindeki Etkisi",
        "body": "UNEP, moda ve tekstil sektörünün küresel sera gazı emisyonlarının yaklaşık yüzde 2–8'inden sorumlu olduğunu tahmin ediyor. Aralığın geniş olması, üretim zincirleri ve hesaplama yöntemleri arasındaki farklılıklarla ilişkilidir.",
        "source": "UNEP",
        "url": "https://www.unep.org/en/news-and-stories/story/putting-brakes-fast-fashion",
    },
    {
        "title": "Avrupa Birliği'nde Tekstil Tüketimi",
        "body": "Avrupa Çevre Ajansı'na göre AB'de kişi başına giyim, ayakkabı ve ev tekstili tüketimi 2019'da 17 kg iken 2022'de 19 kg'a yükseldi. Bu miktar yalnızca giysileri değil, ayakkabı ve ev tekstili ürünlerini de kapsıyor.",
        "source": "European Environment Agency (EEA)",
        "url": "https://www.eea.europa.eu/en/newsroom/news/consumption-of-clothing-footwear-other-textiles-in-the-eu-reaches-new-record-high",
    },
    {
        "title": "Avrupa Birliği'nde Tekstil Atığının Toplanması",
        "body": "EEA verilerine göre AB-27'de 2022 yılında kişi başına yaklaşık 16 kg tekstil atığı oluştu. Bunun 11,1 kg'ı ayrı toplanmayarak evsel atık akışına karışırken, 4,6 kg'ı ayrı toplandı. Ayrı toplama, yeniden kullanım ve geri dönüşüm için önemli bir ilk adımdır.",
        "source": "European Environment Agency (EEA)",
        "url": "https://www.eea.europa.eu/en/circularity/sectoral-modules/textiles/textile-waste-generation-per-person-in-the-eu-per-year/",
    },
    {
        "title": "Tekstil Boyama İşlemlerinin Su Kirliliğiyle İlişkisi",
        "body": "UNEP, tekstil boyama işlemlerinin küresel ölçekte su kirliliği üzerinde önemli baskı oluşturduğunu vurguluyor. Boyama ve terbiye süreçlerinde kullanılan kimyasalların uygun biçimde yönetilmesi, tekstil üretiminin çevresel etkilerini azaltmada önem taşıyor.",
        "source": "UNEP",
        "url": "https://www.unep.org/en/news-and-stories/story/putting-brakes-fast-fashion",
    },
]

# Her soru ve bilgi notu sayfası için ayrı, düşük doygunluklu pastel tonlar.
question_palettes = [
    ("#F1E8E4", "#DCC9C1", "#4A3933", "#B97862", "#F7F0EC", "#8D6255"),
    ("#E7EDF3", "#CAD7E3", "#344957", "#6D91AA", "#F0F4F7", "#526E80"),
    ("#EAEDE2", "#D3DBC4", "#46513B", "#8A9A68", "#F3F5ED", "#66764F"),
    ("#E5EBE5", "#C9D7CB", "#3D5142", "#72947B", "#F0F4F0", "#55735D"),
    ("#EEE8F2", "#D9CBE3", "#4D4058", "#9A7EAA", "#F5F0F7", "#725D80"),
    ("#E3EFED", "#C5DEDA", "#35534F", "#68A096", "#EFF7F5", "#4E7B74"),
    ("#F2E6E8", "#E2C9D0", "#5A3F48", "#B8798B", "#F8F0F2", "#895C69"),
    ("#E8E9F2", "#D0D2E5", "#41445E", "#8589B5", "#F2F2F8", "#62668E"),
    ("#EDE9DF", "#DCD4C3", "#514A3B", "#A58D63", "#F6F3EB", "#796A4D"),
    ("#F7F1D9", "#E8DDAF", "#514A32", "#C2A64D", "#FBF7E8", "#8D783D"),
]
fact_palettes = [
    ("#E7EEF1", "#C9D9E0", "#344B56", "#6D91A0", "#F1F6F8", "#526F7A"),
    ("#F0E9E2", "#DCCFC1", "#514438", "#A7896C", "#F8F3ED", "#79634F"),
    ("#F0EDE1", "#D9D0AE", "#51482F", "#A18B4F", "#F8F5E9", "#786A3C"),
    ("#F1EAF0", "#DEC9D8", "#563D50", "#A87998", "#F8F1F6", "#805C73"),
    ("#F2E8E8", "#E3CDCD", "#594344", "#B77F7F", "#F9F1F1", "#895E5E"),
    ("#E5EEEB", "#C9DDD5", "#3C554C", "#73A18F", "#F0F7F4", "#567968"),
    ("#ECEAF3", "#D5D1E5", "#49445D", "#8983AE", "#F4F3F9", "#69648A"),
    ("#E8F0E8", "#C8DCCB", "#365342", "#78A786", "#F2F8F2", "#52775D"),
    ("#E5EBF1", "#CCD8E5", "#3D4D5E", "#7896B5", "#F1F5F9", "#5A7189"),
]

# --------------------------------------------------
# OTURUM DURUMU
# --------------------------------------------------
if "step" not in st.session_state:
    st.session_state.step = 0
if "answers" not in st.session_state:
    st.session_state.answers = {}
if "stage" not in st.session_state:
    st.session_state.stage = "question"

total_questions = len(questions)

# --------------------------------------------------
# SORULAR
# --------------------------------------------------
if st.session_state.stage == "question":
    i = st.session_state.step
    q = questions[i]
    page_bg, page_border, page_text, page_accent, page_soft, page_detail = question_palettes[i]
    st.markdown(
        f"<style>.question-card {{ background:{page_bg}; border-color:{page_border}; "
        f"box-shadow: inset 0 5px 0 {page_accent}, 0 5px 18px rgba(38,56,47,.045); }} "
        f".question-card h3 {{ color:{page_text} !important; }} "
        f".question-card:after {{ content:\"\"; display:block; height:4px; width:42px; "
        f"background:{page_soft}; border-radius:4px; margin-top:.5rem; }}</style>",
        unsafe_allow_html=True,
    )

    st.progress((i + 1) / total_questions)
    st.markdown(
        f"<div class='small-note'>Soru {i + 1} / {total_questions}</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""<div class="question-card">
        <h3 style="margin:.2rem 0;color:{page_text}">{q['question']}</h3>
        </div>""",
        unsafe_allow_html=True,
    )

    choice = st.radio(
        "Cevabın",
        q["options"],
        index=None,
        key=f"answer_{i}",
        label_visibility="collapsed",
    )

    if st.button("Yanıtı kaydet", use_container_width=True):
        if choice is None:
            st.warning("Devam etmek için bir yanıt seçin.")
        else:
            st.session_state.answers[i] = choice
            # Akış: soru → bilgi notu → soru. Son sorudan sonra sonuç gösterilir.
            if i < total_questions - 1:
                st.session_state.fact_index = i
                st.session_state.stage = "fact"
            else:
                st.session_state.stage = "result"
            st.rerun()

# --------------------------------------------------
# HIZLI MODA BİLGİSİ
# --------------------------------------------------
elif st.session_state.stage == "fact":
    fact = facts[st.session_state.fact_index]
    fact_bg, fact_border, fact_text, fact_accent, fact_soft, fact_detail = fact_palettes[st.session_state.step]
    st.markdown(
        f"<style>.fact-card {{ background:{fact_bg}; border-color:{fact_border}; "
        f"box-shadow: inset 0 5px 0 {fact_accent}; }} "
        f".fact-card h3 {{ color:{fact_text} !important; }} "
        f".fact-card p {{ color:{fact_detail} !important; }} "
        f".fact-card > div:last-child {{ color:{fact_text} !important; }} "
        f".fact-card:after {{ content:\"\"; display:block; height:4px; width:42px; "
        f"background:{fact_soft}; border-radius:4px; margin-top:.5rem; }}</style>",
        unsafe_allow_html=True,
    )
    st.markdown("<div class='pill'>BİLGİLENDİRME</div>", unsafe_allow_html=True)
    st.markdown(
        f"""<div class="fact-card">
        <div style="font-size:.78rem;font-weight:700;letter-spacing:.04em;margin-bottom:.5rem;color:{fact_text}">BİLGİLENDİRME NOTU</div>
        <h3>{fact['title']}</h3>
        <p>{fact['body']}</p>
        <div style="font-size:.85rem;font-weight:800">Kaynak: {fact['source']}</div>
        </div>""",
        unsafe_allow_html=True,
    )
    st.markdown(f"[Kaynağı incele]({fact['url']})")
    if st.button("Sonraki soruya geç", use_container_width=True):
        st.session_state.step += 1
        st.session_state.stage = "question"
        st.rerun()

# --------------------------------------------------
# SONUÇ VE KARAR DESTEĞİ
# --------------------------------------------------
elif st.session_state.stage == "result":
    score = 0
    for i, q in enumerate(questions):
        selected = st.session_state.answers[i]
        option_index = q["options"].index(selected)
        score += q["scores"][option_index]

    total_score = round(score / (total_questions * 4) * 100)

    # Sonuç ekranında dikkat dağıtıcı animasyon kullanılmaz.
    st.markdown("""<style>
    [data-testid="stMarkdownContainer"] h2,
    [data-testid="stMarkdownContainer"] h3,
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary *,
    [data-testid="stExpander"] [data-testid="stMarkdownContainer"] *,
    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] * {
        color: #49351F !important;
        opacity: 1 !important;
    }
    .result-card, .result-card * {
        color: #49351F !important;
        opacity: 1 !important;
    }
    </style>""", unsafe_allow_html=True)
    st.markdown("## Değerlendirme Sonucu")
    st.markdown(
        f"""<div class="result-card">
        <div style="font-size:1.1rem;font-weight:800;color:#34483C">Bilinçli Satın Alma Değerlendirme Puanı</div>
        <div style="font-size:3.2rem;font-weight:900;color:#6B572B">{total_score}<span style="font-size:1.2rem"> / 100</span></div>
        <div style="color:#493F2B">Puan, on soruya verilen yanıtların ağırlıklı toplamına dayanmaktadır.</div>
        </div>""",
        unsafe_allow_html=True,
    )
    st.progress(total_score / 100)

    if total_score >= 80:
        title = "Satın Alma Gerekçesi Görece Güçlü"
        advice = (
            "Yanıtlar; ürün ihtiyacının belirgin olduğunu, kullanım planının görece uzun vadeli "
            "kurulduğunu ve bütçe ile ürün özelliklerinin birlikte değerlendirildiğini göstermektedir. "
            "Bu görünüm, satın alma kararının ihtiyaç temelli ve araştırmaya dayalı olma olasılığını "
            "artırır. Karar öncesinde ürünün kumaş içeriği, dikiş ve işçilik kalitesi, bakım koşulları "
            "ile iade ve onarım olanakları da incelenmelidir. Bu ölçütler de uygun bulunduğunda "
            "satın alma gerekçesi daha tutarlı hale gelecektir."
        )
    elif total_score >= 60:
        title = "Bazı Değişkenlerin Yeniden Değerlendirilmesi Önerilir"
        advice = (
            "Yanıtlar, satın alma kararını destekleyen bazı unsurlar bulunduğunu; ancak ihtiyaç, "
            "kullanım sıklığı, maliyet veya ürün bilgisi başlıklarından en az birinde belirsizlik "
            "olabileceğini göstermektedir. Benzer ürünlerin mevcut gardıroptaki işlevi, ürünün farklı "
            "kombinlerde kullanılabilirliği ve tahmini kullanım süresi yeniden ele alınmalıdır. "
            "Alternatif ürünlerin fiyat ve kalite bakımından karşılaştırılması, kararın daha sağlam "
            "bir temele oturmasına yardımcı olabilir. Belirsizlikler giderilmeden kararın ertelenmesi "
            "değerlendirilebilir."
        )
    elif total_score >= 40:
        title = "Satın Alma Kararı Öncesinde Ek Değerlendirme Gerekli"
        advice = (
            "Yanıtlar, satın alma isteğinin ihtiyaçtan bağımsız etkenlerden veya kısa süreli ilgiden "
            "etkilenebileceğine işaret etmektedir. Ürünün hangi somut ihtiyacı karşılayacağı, ne sıklıkla "
            "kullanılacağı ve mevcut ürünlerle nasıl bir işlevsel fark yaratacağı açıklığa "
            "kavuşturulmalıdır. Reklam, sosyal medya veya indirim gibi dış etkenlerin karar üzerindeki "
            "rolünü yeniden değerlendirmek yararlı olacaktır. Ürünü belirli bir süre bekleme listesinde "
            "tutmak ve bu sürenin sonunda ihtiyacın devam edip etmediğini kontrol etmek daha ölçülü "
            "bir karar süreci sağlayabilir."
        )
    else:
        title = "Mevcut Bulgular Satın Alma Kararını Desteklemiyor"
        advice = (
            "Yanıtlar, ürün için belirgin bir ihtiyaç veya yeterince net bir kullanım planı "
            "bulunmadığını ve satın alma kararının bütçe, alternatifler ya da ürün bilgisi açısından "
            "yeterince temellendirilmediğini göstermektedir. Bu koşullarda satın almayı ertelemek, "
            "mevcut gardıroptaki benzer parçaları yeniden değerlendirmek ve ürünün sağlayacağı "
            "işlevsel katkıyı belirlemek uygun olabilir. İkinci el edinme, onarım, ödünç alma veya "
            "takas gibi seçenekler de incelenebilir. İhtiyaç ve kullanım gerekçesi netleşmeden verilen "
            "kararlar, ürünün kısa sürede kullanılmaması riskini artırabilir."
        )

    st.markdown(f"### {title}")
    st.write(advice)

    st.markdown("### Satın Alma Öncesi Değerlendirme Ölçütleri")
    st.write("• Bu ürünü gerçekten kullanacak mıyım?")
    st.write("• Fiyatı bütçeme uygun mu?")
    st.write("• Benzerini onararak, ödünç alarak veya ikinci el edinerek çözebilir miyim?")
    st.write("• Kumaş ve bakım bilgileri ihtiyacıma uygun mu?")

    with st.expander("Yanıtların Özeti"):
        for i, q in enumerate(questions):
            st.markdown(f"**{i + 1}. {q['question']}**")
            st.write(st.session_state.answers[i])

    st.caption(
        "Bu araç, verdiğin yanıtlara dayalı bilgilendirici bir karar desteğidir; "
        "kesin bir satın alma zorunluluğu veya yasağı değildir."
    )

    if st.button("Yeni değerlendirme başlat", use_container_width=True):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
