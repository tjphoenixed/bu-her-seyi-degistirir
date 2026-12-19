import streamlit as st

# --------------------------------------------------
# 1. SAYFA AYARLARI
# --------------------------------------------------

st.set_page_config(
    page_title="Satın Alma Karar Destek Sistemi",
    page_icon="🛍️",
    layout="centered"
)

st.title("Satın Alma Karar Destek Sistemi")
st.write(
    "Bu sistem, satın almayı düşündüğünüz giysiyi ihtiyaç, kullanım, "
    "ekonomi ve sürdürülebilirlik açısından değerlendirmenize yardımcı olur."
)

# --------------------------------------------------
# 2. SORULAR VE PUANLAMA
# Sorular, seçenekler ve puanlar önceki sürümdeki haliyle korunmuştur.
# --------------------------------------------------

sorular = [
    {
        "kategori": "İhtiyaç",
        "soru": "1. Satın almayı düşündüğünüz ürüne ne ölçüde ihtiyaç duyuyorsunuz?",
        "secenekler": [
            "A) Kesinlikle ihtiyacım var.",
            "B) İhtiyacım olabilir.",
            "C) Yalnızca istiyorum.",
            "D) İhtiyacım yok."
        ],
        "puanlar": [4, 3, 1, 0]
    },
    {
        "kategori": "İhtiyaç",
        "soru": "2. Gardırobunuzda benzer bir ürün bulunuyor mu?",
        "secenekler": [
            "A) Hayır, benzer bir ürünüm yok.",
            "B) Var ancak işlevini yeterince yerine getirmiyor.",
            "C) Birkaç benzer ürünüm var.",
            "D) Birden fazla alternatifim var ve yeterli durumdalar."
        ],
        "puanlar": [4, 3, 1, 0]
    },
    {
        "kategori": "İhtiyaç",
        "soru": "3. Bu ürünü satın almazsanız ne olur?",
        "secenekler": [
            "A) Önemli bir ihtiyacım karşılanmamış olur.",
            "B) Alternatif bulmakta zorlanırım.",
            "C) Mevcut ürünlerimle idare edebilirim.",
            "D) Herhangi bir eksiklik hissetmem."
        ],
        "puanlar": [4, 3, 1, 0]
    },
    {
        "kategori": "İhtiyaç",
        "soru": "4. Ürünü satın alma amacınız nedir?",
        "secenekler": [
            "A) Temel bir giyim ihtiyacımı karşılamak.",
            "B) Mevcut kombinlerimi tamamlamak.",
            "C) Görünüşümü veya tarzımı değiştirmek.",
            "D) Yalnızca ürünü beğendiğim için satın almak."
        ],
        "puanlar": [4, 3, 2, 1]
    },

    {
        "kategori": "Motivasyon",
        "soru": "5. Ürünü satın alma isteğinizin temel kaynağı nedir?",
        "secenekler": [
            "A) Gerçek bir ihtiyaç.",
            "B) Kişisel beğeni.",
            "C) Sosyal medya ve reklamlar.",
            "D) Çevremdeki insanların etkisi."
        ],
        "puanlar": [4, 3, 1, 0]
    },
    {
        "kategori": "Motivasyon",
        "soru": "6. Bu ürünü ne zamandır satın almayı düşünüyorsunuz?",
        "secenekler": [
            "A) Birkaç aydan uzun süredir.",
            "B) Birkaç haftadır.",
            "C) Birkaç gündür.",
            "D) Yeni gördüm ve şimdi istiyorum."
        ],
        "puanlar": [4, 3, 2, 0]
    },
    {
        "kategori": "Motivasyon",
        "soru": "7. Ürünü satın alma kararınızda indirim ve kampanyalar ne ölçüde etkili?",
        "secenekler": [
            "A) Hiç etkili değil.",
            "B) Bir miktar etkili.",
            "C) Oldukça etkili.",
            "D) Satın alma kararımın temel nedeni."
        ],
        "puanlar": [4, 3, 1, 0]
    },
    {
        "kategori": "Motivasyon",
        "soru": "8. Ürünü satın alma isteğiniz daha çok hangi duygudan kaynaklanıyor?",
        "secenekler": [
            "A) İhtiyaç ve gereklilik.",
            "B) Uzun süreli beğeni.",
            "C) Heyecan ve anlık istek.",
            "D) Fırsatı kaçırma endişesi."
        ],
        "puanlar": [4, 3, 1, 0]
    },

    {
        "kategori": "Alternatifler",
        "soru": "9. İhtiyacınızı mevcut giysilerinizle karşılayabilir misiniz?",
        "secenekler": [
            "A) Hayır.",
            "B) Kısmen.",
            "C) Büyük ölçüde.",
            "D) Evet, tamamen."
        ],
        "puanlar": [4, 3, 1, 0]
    },
    {
        "kategori": "Alternatifler",
        "soru": "10. Benzer bir ürünü ikinci el olarak edinmeyi düşünür müsünüz?",
        "secenekler": [
            "A) Kesinlikle düşünürüm.",
            "B) Uygun koşullarda düşünebilirim.",
            "C) Tercih etmem.",
            "D) Kesinlikle tercih etmem."
        ],
        "puanlar": [0, 1, 3, 4]
    },
    {
        "kategori": "Alternatifler",
        "soru": "11. İhtiyacınızı karşılamak için mevcut bir giysinizi onarmak veya dönüştürmek mümkün mü?",
        "secenekler": [
            "A) Hayır, mümkün değil.",
            "B) Pek mümkün görünmüyor.",
            "C) Muhtemelen.",
            "D) Evet, kesinlikle."
        ],
        "puanlar": [0, 1, 3, 4]
    },
    {
        "kategori": "Alternatifler",
        "soru": "12. Satın almayı düşündüğünüz ürünün benzerlerinden ayrılan belirgin bir özelliği var mı?",
        "secenekler": [
            "A) İşlevsel açıdan önemli farklılıkları var.",
            "B) Birkaç küçük farklılığı var.",
            "C) Yalnızca tasarım açısından farklı.",
            "D) Belirgin bir farklılığı yok."
        ],
        "puanlar": [4, 3, 1, 0]
    },

    {
        "kategori": "Kullanım",
        "soru": "13. Ürünü ne sıklıkla kullanmayı düşünüyorsunuz?",
        "secenekler": [
            "A) Haftada birkaç kez.",
            "B) Haftada bir kez.",
            "C) Ayda birkaç kez.",
            "D) Nadiren."
        ],
        "puanlar": [4, 3, 1, 0]
    },
    {
        "kategori": "Kullanım",
        "soru": "14. Ürünü kaç farklı kombinle kullanabileceğinizi düşünüyorsunuz?",
        "secenekler": [
            "A) Beşten fazla.",
            "B) Üç-dört.",
            "C) Bir-iki.",
            "D) Yalnızca belirli bir kombinle."
        ],
        "puanlar": [4, 3, 1, 0]
    },
    {
        "kategori": "Kullanım",
        "soru": "15. Ürünü ne kadar süre kullanmayı planlıyorsunuz?",
        "secenekler": [
            "A) Üç yıldan uzun.",
            "B) Bir-üç yıl.",
            "C) Altı ay-bir yıl.",
            "D) Altı aydan kısa."
        ],
        "puanlar": [4, 3, 1, 0]
    },
    {
        "kategori": "Kullanım",
        "soru": "16. Ürünün modasının geçmesi durumunda kullanmaya devam eder misiniz?",
        "secenekler": [
            "A) Kesinlikle devam ederim.",
            "B) Büyük ihtimalle devam ederim.",
            "C) Kararsızım.",
            "D) Muhtemelen kullanmayı bırakırım."
        ],
        "puanlar": [4, 3, 2, 0]
    },
    {
        "kategori": "Kullanım",
        "soru": "17. Ürünün kullanım ömrünü hangi faktörün belirleyeceğini düşünüyorsunuz?",
        "secenekler": [
            "A) Malzeme ve üretim kalitesi.",
            "B) Ürünün kullanım sıklığı.",
            "C) Moda ve kişisel tercihler.",
            "D) Birkaç faktörün birlikte etkisi."
        ],
        "puanlar": [4, 3, 1, 3]
    },

    {
        "kategori": "Ekonomi",
        "soru": "18. Ürünün fiyatını nasıl değerlendiriyorsunuz?",
        "secenekler": [
            "A) Kalitesine ve kullanım ömrüne göre uygun.",
            "B) Biraz pahalı ancak kabul edilebilir.",
            "C) Oldukça pahalı.",
            "D) İhtiyacım olmadığı için fiyatı gereksiz buluyorum."
        ],
        "puanlar": [4, 3, 1, 0]
    },
    {
        "kategori": "Ekonomi",
        "soru": "19. Bu satın alma bütçenizi nasıl etkiler?",
        "secenekler": [
            "A) Bütçemi olumsuz etkilemez.",
            "B) Küçük bir harcama kısıtlaması gerektirir.",
            "C) Bütçemi önemli ölçüde zorlar.",
            "D) Karşılamakta zorlanırım."
        ],
        "puanlar": [4, 3, 1, 0]
    },
    {
        "kategori": "Ekonomi",
        "soru": "20. Satın almadan önce alternatif ürünleri araştırdınız mı?",
        "secenekler": [
            "A) Birçok alternatifi karşılaştırdım.",
            "B) Birkaç alternatifi inceledim.",
            "C) Yalnızca bir alternatife baktım.",
            "D) Hayır, araştırmadım."
        ],
        "puanlar": [4, 3, 2, 0]
    },
    {
        "kategori": "Ekonomi",
        "soru": "21. Ürünü indirimde olmasaydı da satın alır mıydınız?",
        "secenekler": [
            "A) Evet, kesinlikle.",
            "B) Muhtemelen.",
            "C) Kararsızım.",
            "D) Hayır."
        ],
        "puanlar": [4, 3, 2, 0]
    },

    {
        "kategori": "Sürdürülebilirlik",
        "soru": "22. Ürünün hangi malzemelerden üretildiğini biliyor musunuz?",
        "secenekler": [
            "A) Malzemelerini ve özelliklerini biliyorum.",
            "B) Temel malzemelerini biliyorum.",
            "C) Yalnızca etiketinde yazanları biliyorum.",
            "D) Bilgi sahibi değilim."
        ],
        "puanlar": [4, 3, 2, 0]
    },
    {
        "kategori": "Sürdürülebilirlik",
        "soru": "23. Ürünün üretiminde çevresel etkileri azaltılmış malzemelerin kullanılmasına ne ölçüde önem veriyorsunuz?",
        "secenekler": [
            "A) Çok önemli.",
            "B) Önemli.",
            "C) Pek önemli değil.",
            "D) Hiç önemli değil."
        ],
        "puanlar": [4, 3, 1, 0]
    },
    {
        "kategori": "Sürdürülebilirlik",
        "soru": "24. Satın aldığınız giysilerin kullanım ömrü sonunda nasıl değerlendirileceğini düşünüyor musunuz?",
        "secenekler": [
            "A) Yeniden kullanım veya geri dönüşüm seçeneklerini araştırırım.",
            "B) Zaman zaman düşünürüm.",
            "C) Nadiren düşünürüm.",
            "D) Hayır, dikkate almam."
        ],
        "puanlar": [4, 3, 1, 0]
    }
]

# --------------------------------------------------
# 3. KRİTER AĞIRLIKLARI (ÖNCEKİ SÜRÜMLE AYNI)
# --------------------------------------------------

kriterler = {
    "İhtiyaç": 0.25,
    "Motivasyon": 0.15,
    "Alternatifler": 0.15,
    "Kullanım": 0.20,
    "Ekonomi": 0.15,
    "Sürdürülebilirlik": 0.10
}

# --------------------------------------------------
# 4. BİLGİ KARTLARI
# Her sorudan sonra sırayla bir bilgi kartı gösterilir.
# Kaynaklar: UNEP ve Avrupa Çevre Ajansı (EEA).
# --------------------------------------------------

bilgi_kartlari = [
    {
        "baslik": "Her saniye bir çöp kamyonu dolusu tekstil atığı",
        "bilgi": "Dünya genelinde her yıl yaklaşık 92 milyon ton tekstil atığı oluşuyor. Bu, her saniye bir çöp kamyonu dolusu tekstilin çöpe gönderilmesine veya yakılmasına eşdeğer.",
        "kaynak": "UNEP (2025)",
        "url": "https://www.unep.org/en/news-and-stories/technical-highlight/sustainable-fashion-take-centre-stage-zero-waste-day"
    },
    {
        "baslik": "Eski kıyafetlerin yüzde 1'inden azı yeni kıyafete dönüşüyor",
        "bilgi": "Giysi üretiminde kullanılan materyallerin yüzde 1'inden azı, yeni giysilerin üretiminde yeniden değerlendiriliyor.",
        "kaynak": "Ellen MacArthur Foundation",
        "url": "https://content.ellenmacarthurfoundation.org/m/6d5071bb8a5f05a2/original/A-New-Textiles-Economy-Redesigning-fashions-future.pdf"
    },
    {
        "baslik": "Bir kot pantolon için binlerce litre su",
        "bilgi": "Bir kot pantolonun üretimi, üretim koşullarına bağlı olarak yaklaşık 3.000–4.000 litre su gerektirebiliyor.",
        "kaynak": "UNEP",
        "url": "https://www.unep.org/en/news-and-stories/story/cleaning-couture-whats-your-jeans"
    },
    {
        "baslik": "Kıyafetlerimiz okyanuslara mikroplastik bırakıyor",
        "bilgi": "Giysiler ve diğer tekstil ürünleri, okyanuslara ulaşan yıllık mikroplastik kayıplarının yaklaşık yüzde 9'undan sorumlu. Sentetik kumaşlar yıkama sırasında mikro lifler salabiliyor.",
        "kaynak": "UNEP",
        "url": "https://www.unep.org/en/news-and-stories/story/fashions-tiny-hidden-secret"
    },
    {
        "baslik": "Daha fazla kıyafet üretiyor, daha kısa süre kullanıyoruz",
        "bilgi": "2000–2015 yılları arasında küresel giysi üretimi iki katına çıkarken kıyafetlerin kullanım süresi yüzde 36 azaldı.",
        "kaynak": "UNEP / Ellen MacArthur Foundation",
        "url": "https://www.unep.org/en/news-and-stories/technical-highlight/sustainable-fashion-take-centre-stage-zero-waste-day"
    },
    {
        "baslik": "Tekstil sektörü küresel emisyonların önemli bir bölümünü oluşturuyor",
        "bilgi": "Tekstil değer zincirinin küresel sera gazı emisyonlarındaki payının yüzde 2–8 arasında olduğu tahmin ediliyor.",
        "kaynak": "UNEP",
        "url": "https://www.unep.org/en/news-and-stories/story/putting-brakes-fast-fashion"
    },
    {
        "baslik": "Avrupa'da kişi başına tekstil tüketiminin kaynak maliyeti",
        "bilgi": "EEA'nın 2020 verilerine göre AB'de kişi başına tekstil tüketimi yaklaşık 9 m³ su, 400 m² arazi ve 391 kg ham madde kullanımıyla ilişkilendirildi.",
        "kaynak": "European Environment Agency",
        "url": "https://www.eea.europa.eu/en/about/contact-us/faqs/what-are-the-environmental-impacts-of-textiles/"
    },
    {
        "baslik": "Tekstil tüketimi Avrupa'nın önemli çevresel baskı alanlarından biri",
        "bilgi": "2022 yılında tekstil tüketimi, Avrupa'daki 12 hane halkı tüketim kategorisi arasında çevresel ve iklimsel baskılar bakımından ortalama beşinci sırada yer aldı.",
        "kaynak": "European Environment Agency",
        "url": "https://www.eea.europa.eu/en/analysis/publications/circularity-of-the-eu-textiles-value-chain-in-numbers"
    }
]


# --------------------------------------------------
# 5. OTURUM DURUMUNU BAŞLAT
# --------------------------------------------------

if "asama" not in st.session_state:
    st.session_state.asama = "soru"
if "soru_index" not in st.session_state:
    st.session_state.soru_index = 0
if "cevaplar" not in st.session_state:
    st.session_state.cevaplar = {}

# --------------------------------------------------
# 6. SORU EKRANI: TEK SEFERDE YALNIZCA BİR SORU
# --------------------------------------------------

if st.session_state.asama == "soru":
    i = st.session_state.soru_index
    soru = sorular[i]

    st.subheader("Satın Alma Değerlendirme Anketi")
    st.progress(i / len(sorular))
    st.caption(f"{i + 1} / {len(sorular)}. soru")

    st.markdown(f"### {soru['kategori']}")
    st.markdown(f"**{soru['soru']}**")

    secim = st.radio(
        "Cevabınızı seçiniz:",
        options=soru["secenekler"],
        index=None,
        key=f"cevap_{i}"
    )

    if st.button("Bir sonraki soruya geçin", use_container_width=True):
        if secim is None:
            st.warning("Devam etmeden önce lütfen bir seçenek işaretleyiniz.")
        else:
            st.session_state.cevaplar[i] = secim
            st.session_state.asama = "bilgi"
            st.rerun()

# --------------------------------------------------
# 7. BİLGİ EKRANI: HER SORUDAN SONRA BİR BİLGİ
# --------------------------------------------------

elif st.session_state.asama == "bilgi":
    i = st.session_state.soru_index

    # 8 bilgi kartı 24 soruda sırayla tekrar kullanılır.
    kart = bilgi_kartlari[i % len(bilgi_kartlari)]

    st.subheader("Biliyor muydunuz?")
    st.markdown(f"### {kart['baslik']}")
    st.info(kart["bilgi"])
    st.markdown(
        f"Kaynak: [{kart['kaynak']}]({kart['url']})"
    )

    st.progress((i + 1) / len(sorular))

    if st.button("İleri", use_container_width=True):
        if i + 1 < len(sorular):
            st.session_state.soru_index += 1
            st.session_state.asama = "soru"
        else:
            st.session_state.asama = "sonuc"
        st.rerun()

# --------------------------------------------------
# 8. SONUÇLARI HESAPLA VE DÖRT PROFİLDEN BİRİNİ GÖSTER
# --------------------------------------------------

elif st.session_state.asama == "sonuc":
    kriter_sonuclari = {}

    for kriter in kriterler:
        ilgili_puanlar = []

        for i, soru in enumerate(sorular):
            if soru["kategori"] == kriter:
                cevap = st.session_state.cevaplar[i]
                secenek_index = soru["secenekler"].index(cevap)
                ilgili_puanlar.append(soru["puanlar"][secenek_index])

        kriter_puani = (
            sum(ilgili_puanlar) / (len(ilgili_puanlar) * 4)
        ) * 100
        kriter_sonuclari[kriter] = kriter_puani

    toplam_puan = sum(
        kriter_sonuclari[kriter] * agirlik
        for kriter, agirlik in kriterler.items()
    )
    toplam_puan = round(toplam_puan, 2)

    st.success("Değerlendirme tamamlandı!")
    st.header("Değerlendirme Sonucunuz")
    st.metric("Ağırlıklı Toplam Puan", f"{toplam_puan}/100")
    st.progress(toplam_puan / 100)

    # Dört farklı sonuç profili
    if toplam_puan >= 75:
        profil = "Planlı ve ihtiyaç odaklı tüketici"
        oner = (
            "Yanıtlarınız, satın alma kararınızı çoğunlukla ihtiyaç, kullanım "
            "ve bütçe gibi somut ölçütlere dayandırdığınızı gösteriyor. "
            "Bir ürünü almadan önce neden ihtiyaç duyduğunuzu ve onu ne kadar "
            "kullanacağınızı düşünmeniz güçlü bir alışkanlık. Bu yaklaşımı "
            "koruyun; satın almadan önce ürünün malzeme ve üretim bilgilerini "
            "de kontrol ederek kararınızı daha bilinçli hâle getirebilirsiniz."
        )
        st.success(f"Sonuç profili: {profil}")
    elif toplam_puan >= 50:
        profil = "Dengeli ancak zaman zaman kararsız tüketici"
        oner = (
            "Yanıtlarınız, satın alma kararlarında ihtiyaç ve kullanım "
            "faktörlerini dikkate aldığınızı; ancak bazı durumlarda kişisel "
            "beğeni, kampanyalar veya alternatifler arasında kararsız "
            "kalabildiğinizi düşündürüyor. Bu oldukça tanıdık bir tüketim "
            "ikilemi: Bir ürünü beğenmek, ona mutlaka ihtiyaç duyduğunuz "
            "anlamına gelmez. Karar vermeden önce gardırobunuzdaki benzer "
            "ürünleri kontrol etmek ve alışverişi kısa bir süre ertelemek "
            "daha net düşünmenize yardımcı olabilir."
        )
        st.warning(f"Sonuç profili: {profil}")
    elif toplam_puan >= 25:
        profil = "Beğeni ve dış etkilerden etkilenebilen tüketici"
        oner = (
            "Yanıtlarınız, satın alma isteğinizin bazı durumlarda gerçek "
            "ihtiyaçtan çok ürünü beğenme, indirimler, sosyal medya veya "
            "anlık heyecanla şekillenebildiğini gösteriyor. Bu, özellikle "
            "sürekli yeni ürünlerle karşılaşılan dijital ortamlarda kolayca "
            "gelişebilen bir alışkanlık. Bir ürünü gördüğünüz anda karar "
            "vermek yerine kendinize düşünme süresi tanıyın; onu kaç farklı "
            "şekilde ve ne sıklıkla kullanacağınızı gözünüzde canlandırın. "
            "Böylece gerçekten istediğiniz ürünle yalnızca o an ilginizi "
            "çeken ürünü ayırt etmeniz kolaylaşır."
        )
        st.warning(f"Sonuç profili: {profil}")
    else:
        profil = "Dürtüsel satın alma eğilimi yüksek tüketici"
        oner = (
            "Yanıtlarınız, bu alışveriş kararının güçlü bir ihtiyaçtan "
            "ziyade anlık istek, sınırlı alternatif değerlendirmesi veya "
            "ürünü hemen edinme düşüncesiyle şekilleniyor olabileceğine "
            "işaret ediyor. Bu bir kişilik etiketi değil; yalnızca bu ürüne "
            "ilişkin cevaplarınızın gösterdiği eğilimdir. Satın almadan önce "
            "kendinize şu üç soruyu sorun: Buna gerçekten ihtiyacım var mı, "
            "benzer bir ürünüm var mı ve bunu düzenli olarak kullanacak mıyım? "
            "Kararı bir gün ertelemek ve indirim baskısından bağımsız "
            "değerlendirmek daha bilinçli seçim yapmanıza yardımcı olabilir."
        )
        st.error(f"Sonuç profili: {profil}")

    st.subheader("Alışveriş Alışkanlıklarınıza Özel Değerlendirme")
    st.write(oner)

    # Yanıtların içeriğine göre kullanıcıya özgü gözlemler oluştur.
    kisisel_gozlemler = []

    if st.session_state.cevaplar[4] == sorular[4]["secenekler"][2]:
        kisisel_gozlemler.append(
            "Ürüne ilginizde sosyal medya ve reklamların etkisi bulunuyor. "
            "Bir ürünü çevrim içi ortamda sık görmek, ona gerçekten ihtiyaç "
            "duyduğunuz anlamına gelmeyebilir."
        )
    elif st.session_state.cevaplar[4] == sorular[4]["secenekler"][3]:
        kisisel_gozlemler.append(
            "Çevrenizdeki insanların tercihleri satın alma isteğinizi "
            "etkileyebiliyor. Kendi ihtiyacınızı başkalarının tercihinden "
            "ayrı değerlendirmek kararınızı netleştirebilir."
        )

    if st.session_state.cevaplar[6] in [
        sorular[6]["secenekler"][2], sorular[6]["secenekler"][3]
    ]:
        kisisel_gozlemler.append(
            "İndirim ve kampanyalar kararınızda belirgin bir rol oynuyor. "
            "İndirimin, ihtiyacınız olmayan bir ürünü gerekli hâle "
            "getirmediğini hatırlamak faydalı olabilir."
        )

    if st.session_state.cevaplar[7] in [
        sorular[7]["secenekler"][2], sorular[7]["secenekler"][3]
    ]:
        kisisel_gozlemler.append(
            "Yanıtlarınız, bu alışverişte anlık heyecan veya fırsatı kaçırma "
            "endişesinin etkili olabileceğini gösteriyor. Bir süre beklemek, "
            "isteğinizin kalıcı olup olmadığını anlamanızı sağlayabilir."
        )

    if st.session_state.cevaplar[8] in [
        sorular[8]["secenekler"][2], sorular[8]["secenekler"][3]
    ]:
        kisisel_gozlemler.append(
            "Mevcut giysileriniz bu ihtiyacı en azından büyük ölçüde "
            "karşılayabiliyor. Yeni bir ürün almadan önce gardırobunuzdaki "
            "alternatifleri yeniden değerlendirebilirsiniz."
        )

    if st.session_state.cevaplar[9] in [
        sorular[9]["secenekler"][0], sorular[9]["secenekler"][1]
    ]:
        kisisel_gozlemler.append(
            "İkinci el seçeneklere açık olmanız, yeni ürün satın almadan "
            "önce farklı edinme yollarını da değerlendirdiğinizi gösteriyor. "
            "Bu yaklaşımınızı sürdürmeniz olumlu."
        )

    if st.session_state.cevaplar[10] in [
        sorular[10]["secenekler"][0], sorular[10]["secenekler"][1]
    ]:
        kisisel_gozlemler.append(
            "Mevcut bir giysiyi onarma veya dönüştürme olasılığını "
            "düşünmeniz, kullan-at yaklaşımı yerine elinizdekileri "
            "değerlendirmeye yatkın olduğunuzu gösteriyor."
        )

    if st.session_state.cevaplar[12] in [
        sorular[12]["secenekler"][2], sorular[12]["secenekler"][3]
    ]:
        kisisel_gozlemler.append(
            "Ürünü sık kullanmayacağınızı öngörüyorsunuz. Satın almadan "
            "önce gerçekten ne sıklıkla ihtiyaç duyacağınızı ve bu parçanın "
            "gardırobunuzda ne kadar yer bulacağını düşünün."
        )

    if st.session_state.cevaplar[13] in [
        sorular[13]["secenekler"][2], sorular[13]["secenekler"][3]
    ]:
        kisisel_gozlemler.append(
            "Ürünü az sayıda kombinle kullanabileceğinizi düşünüyorsunuz. "
            "Gardırobunuzdaki mevcut parçalarla uyumunu kontrol etmek, "
            "kullanım olasılığını daha gerçekçi değerlendirmenize yardımcı olur."
        )

    if st.session_state.cevaplar[18] in [
        sorular[18]["secenekler"][2], sorular[18]["secenekler"][3]
    ]:
        kisisel_gozlemler.append(
            "Bu alışverişin bütçenizi zorlayabileceğini belirtiyorsunuz. "
            "Satın alma kararını ertelemek ve bütçenizi yeniden gözden "
            "geçirmek daha rahat bir seçim yapmanızı sağlayabilir."
        )

    if st.session_state.cevaplar[19] in [
        sorular[19]["secenekler"][2], sorular[19]["secenekler"][3]
    ]:
        kisisel_gozlemler.append(
            "Alternatifleri sınırlı ölçüde araştırmışsınız. Benzer ürünleri "
            "fiyat, kalite ve kullanım ömrü açısından karşılaştırmak "
            "kararınızın dayanağını güçlendirebilir."
        )

    if st.session_state.cevaplar[21] == sorular[21]["secenekler"][3]:
        kisisel_gozlemler.append(
            "Ürünün malzeme içeriği hakkında yeterli bilgiye sahip "
            "olmadığınızı belirtiyorsunuz. Satın almadan önce etiketi ve "
            "üretici tarafından sunulan ürün bilgilerini inceleyebilirsiniz."
        )

    if st.session_state.cevaplar[22] in [
        sorular[22]["secenekler"][2], sorular[22]["secenekler"][3]
    ]:
        kisisel_gozlemler.append(
            "Üretimde çevresel etkileri azaltılmış malzemeler şu an "
            "kararınızda öncelikli görünmüyor. Malzeme içeriğini ve "
            "üretim bilgilerini de değerlendirme ölçütlerinize ekleyebilirsiniz."
        )

    if st.session_state.cevaplar[23] in [
        sorular[23]["secenekler"][2], sorular[23]["secenekler"][3]
    ]:
        kisisel_gozlemler.append(
            "Giysilerin kullanım ömrü sonundaki durumunu nadiren "
            "düşünüyorsunuz. Bir ürünü almadan önce onarılabilir, yeniden "
            "kullanılabilir veya geri dönüştürülebilir olup olmadığını "
            "araştırmak iyi bir alışkanlık olabilir."
        )

    if kisisel_gozlemler:
        st.markdown("**Yanıtlarınızdan öne çıkan noktalar:**")
        for gozlem in kisisel_gozlemler[:4]:
            st.write(f"• {gozlem}")
    else:
        st.write(
            "Yanıtlarınızda özellikle dikkat çeken bir riskli alışkanlık "
            "öne çıkmadı. İhtiyaç, kullanım ve bütçe değerlendirmelerinizi "
            "sürdürmeniz olumlu bir yaklaşım."
        )

    # Kişisel değerlendirmeyi kriterlerin güçlü ve geliştirmeye açık
    # yönleriyle ilişkilendir.
    en_guclu = max(kriter_sonuclari, key=kriter_sonuclari.get)
    gelistirilecek = min(kriter_sonuclari, key=kriter_sonuclari.get)

    st.markdown(
        f"**Öne çıkan yönünüz:** {en_guclu} kriterindeki puanınız "
        f"%{kriter_sonuclari[en_guclu]:.0f}. "
        f"**Üzerinde düşünebileceğiniz alan:** {gelistirilecek} "
        f"kriterindeki puanınız %{kriter_sonuclari[gelistirilecek]:.0f}."
    )

    tavsiyeler = {
        "İhtiyaç": "Yeni bir ürün almadan önce gardırobunuzda aynı ihtiyacı karşılayan bir parça olup olmadığını kontrol edin.",
        "Motivasyon": "Reklam, sosyal medya ve indirimlerin kararınızı ne kadar etkilediğini fark etmeye çalışın.",
        "Alternatifler": "Satın almadan önce ikinci el, ödünç alma, takas veya mevcut ürünü onarma seçeneklerini değerlendirin.",
        "Kullanım": "Ürünü ne sıklıkla ve kaç farklı şekilde kullanabileceğinizi önceden düşünün.",
        "Ekonomi": "Fiyatı yalnızca indirim oranına göre değil, bütçenize ve beklenen kullanım süresine göre değerlendirin.",
        "Sürdürülebilirlik": "Malzeme içeriği, üretim bilgileri ve ürünün kullanım ömrü sonundaki seçenekleri hakkında bilgi arayın."
    }

    st.info(tavsiyeler[gelistirilecek])

    st.subheader("Kriter Bazında Analiz")
    for kriter, puan in kriter_sonuclari.items():
        st.write(f"**{kriter}: {puan:.2f}/100**")
        st.progress(puan / 100)
        agirlik = kriterler[kriter]
        katkı = puan * agirlik
        st.caption(
            f"Ağırlık: %{agirlik * 100:.0f} | "
            f"Ağırlıklı katkı: {katkı:.2f}"
        )

    st.info(
        "Bu sonuç, verdiğiniz cevaplara ve sistemde tanımlanan ağırlık "
        "katsayılarına dayalı bir değerlendirmedir; kesin bir satın alma "
        "zorunluluğu veya yasağı değildir."
    )
    st.caption(
        "Not: Sürdürülebilirlik puanı tüketicinin sürdürülebilirlik "
        "farkındalığını ölçmektedir; ürünün gerçek çevresel performansını ölçmez."
    )

    if st.button("Yeni değerlendirme başlat", use_container_width=True):
        for anahtar in list(st.session_state.keys()):
            del st.session_state[anahtar]
        st.rerun()
