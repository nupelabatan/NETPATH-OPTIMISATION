
import streamlit as st
import pandas as pd

from data_simulation import generate_network_data
from network_analysis import analyze_network
from prediction_model import station_models
from uncertainty_analysis import calculate_uncertainty
from safe_decision import make_safe_decision
from intervention_simulation import simulate_interventions
from performance_comparison import compare_performance


# ==================================================
# 1. SAYFA AYARLARI
# ==================================================

st.set_page_config(
    page_title="NETPATH OPTIMISATION",
    page_icon="📡",
    layout="wide"
)

st.title("📡 NETPATH OPTIMISATION")

st.subheader(
    "Yapay Zekâ Destekli Güvenli Mobil Şebeke Optimizasyonu"
)

st.markdown("""
NETPATH, mobil baz istasyonlarının performansını analiz eden,
makine öğrenmesi ile ağ yükünü tahmin eden ve güvenli müdahale
kararları üreten yapay zekâ destekli bir simülasyon sistemidir.
""")

st.info(
    "Sistem, müdahaleleri simülasyon ortamında değerlendirir. "
    "Gerçek mobil şebekeye otomatik müdahale gerçekleştirmez."
)


# ==================================================
# 2. SİMÜLASYONU BAŞLAT
# ==================================================

if "network_data" not in st.session_state:
    st.session_state.network_data = None


col_button, col_reset = st.columns([1, 1])

with col_button:

    if st.button(
        "🚀 Ağ Simülasyonunu Başlat",
        type="primary",
        use_container_width=True
    ):

        st.session_state.network_data = generate_network_data()


with col_reset:

    if st.button(
        "🔄 Yeni Simülasyon",
        use_container_width=True
    ):

        st.session_state.network_data = generate_network_data()


if st.session_state.network_data is None:

    st.markdown("---")
    st.header("Sistem Hazır")

    st.write(
        "Ağ simülasyonunu başlatarak baz istasyonlarının "
        "analizini gerçekleştirebilirsin."
    )

    st.stop()


# ==================================================
# 3. AĞ VERİLERİNİ ANALİZ ET
# ==================================================

network_data = st.session_state.network_data

analysis_results = analyze_network(network_data)

analysis_by_station = {
    result["base_station"]: result
    for result in analysis_results
}


# ==================================================
# 4. GENEL AĞ DURUMU
# ==================================================

st.markdown("---")
st.header("📊 Genel Ağ Durumu")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Baz İstasyonu Sayısı",
    len(network_data)
)

col2.metric(
    "Ortalama Ağ Yükü",
    f"%{network_data['load'].mean():.2f}"
)

col3.metric(
    "Ortalama Gecikme",
    f"{network_data['latency'].mean():.2f} ms"
)

col4.metric(
    "Ortalama Paket Kaybı",
    f"%{network_data['packet_loss'].mean():.2f}"
)

st.subheader("Mevcut Baz İstasyonu Verileri")

st.dataframe(
    network_data,
    use_container_width=True,
    hide_index=True
)


# ==================================================
# 5. BAZ İSTASYONU BAZLI ANALİZLER
# ==================================================

st.markdown("---")
st.header("📡 Baz İstasyonu Bazlı Analizler")

for index, station in network_data.iterrows():

    station_name = station["base_station"]

    analysis_result = analysis_by_station[station_name]

    model_info = station_models.get(station_name)

    st.markdown("---")

    st.header(f"🏢 {station_name}")

    # ==================================================
    # 5.1 MEVCUT İSTASYON VERİLERİ
    # ==================================================

    st.markdown("### 📋 Mevcut Ağ Verileri")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Ağ Yükü",
        f"%{station['load']:.2f}"
    )

    c2.metric(
        "Sinyal Gücü",
        f"{station['signal_strength']} dBm"
    )

    c3.metric(
        "Gecikme",
        f"{station['latency']} ms"
    )

    c4.metric(
        "Paket Kaybı",
        f"%{station['packet_loss']:.2f}"
    )

    # ==================================================
    # 5.2 AĞ ANALİZİ
    # ==================================================

    st.markdown("### 🔍 Ağ Analizi")

    if analysis_result["status"] == "NORMAL":

        st.success(
            "İstasyonda önemli bir ağ sorunu tespit edilmedi."
        )

    else:

        st.warning(
            "İstasyonda ağ sorunları tespit edildi."
        )

        for problem in analysis_result["problems"]:

            st.write(f"• {problem}")

    # ==================================================
    # 5.3 YAPAY ZEKÂ TAHMİNİ
    # ==================================================

    st.markdown("### 🤖 Yapay Zekâ Destekli Ağ Yükü Tahmini")

    if model_info is None:

        st.error(
            "Bu istasyon için eğitilmiş model bulunamadı."
        )

        continue

    sample = pd.DataFrame(
        [{
            "time_step": 31,
            "signal_strength": station["signal_strength"],
            "latency": station["latency"],
            "packet_loss": station["packet_loss"]
        }]
    )

    uncertainty_result = calculate_uncertainty(
        model_info["model"],
        sample
    )

    prediction = uncertainty_result["prediction"]

    uncertainty = uncertainty_result["uncertainty"]

    uncertainty_level = uncertainty_result["level"]

    p1, p2, p3 = st.columns(3)

    p1.metric(
        "Tahmin Edilen Ağ Yükü",
        f"%{prediction:.2f}"
    )

    p2.metric(
        "Tahmin Belirsizliği",
        uncertainty
    )

    p3.metric(
        "Belirsizlik Seviyesi",
        uncertainty_level
    )

    st.markdown("#### 📈 Model Başarı Metrikleri")

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "MAE",
        round(model_info["mae"], 3)
    )

    m2.metric(
        "RMSE",
        round(model_info["rmse"], 3)
    )

    m3.metric(
        "R²",
        round(model_info["r2"], 3)
    )

    # ==================================================
    # 5.4 AKILLI GÜVENLİ KARAR MERKEZİ
    # ==================================================

    decision_result = make_safe_decision(
        station,
        analysis_result,
        uncertainty_result
    )

    risk = decision_result["risk"]

    decision = decision_result["decision"]

    risk_score = decision_result["risk_score"]

    reasons = decision_result["reason"]

    st.markdown("---")

    with st.container(border=True):

        st.markdown(
            "## 🛡️ AKILLI GÜVENLİ KARAR MERKEZİ"
        )

        st.caption(
            "RİSK DEĞERLENDİRMESİ  |  "
            "TAHMİN GÜVENİLİRLİĞİ  |  "
            "GÜVENLİ MÜDAHALE KONTROLÜ"
        )

        st.divider()

        d1, d2, d3 = st.columns(3)

        d1.metric(
            "RİSK SEVİYESİ",
            risk
        )

        d2.metric(
            "TOPLAM RİSK PUANI",
            risk_score
        )

        d3.metric(
            "TAHMİN BELİRSİZLİĞİ",
            decision_result["uncertainty_level"]
        )

        st.divider()

        st.markdown("### 🎯 SİSTEMİN ÜRETTİĞİ KARAR")

        if risk == "YUKSEK":

            st.error(
                f"🚨 {decision}",
                icon="🚨"
            )

        elif risk == "ORTA":

            st.warning(
                f"⚠️ {decision}",
                icon="⚠️"
            )

        else:

            st.success(
                f"✅ {decision}",
                icon="✅"
            )

        st.divider()

        st.markdown("### 🔎 KARARIN GEREKÇELERİ")

        for reason in reasons:

            st.markdown(f"- {reason}")

        st.divider()

        st.markdown(
            "### ⚙️ KARAR MEKANİZMASININ ÖNCELİKLERİ"
        )

        st.markdown("""
        | Öncelik | Değerlendirme |
        |---|---|
        | 1 | Yapay zekâ tahmin belirsizliği |
        | 2 | Kritik ağ koşullarının kontrolü |
        | 3 | Toplam risk puanının hesaplanması |
        | 4 | İnsan onayı gereksiniminin belirlenmesi |
        | 5 | Güvenli müdahale kararının üretilmesi |
        """)

        st.caption(
            "Karar mekanizması, ağ ölçümlerini ve "
            "yapay zekâ tahmin belirsizliğini birlikte değerlendirir."
        )

    # ==================================================
    # 5.5 MÜDAHALE SİMÜLASYONU
    # ==================================================

    st.markdown("---")

    st.markdown("### ⚙️ Müdahale Senaryoları")

    scenarios = simulate_interventions(station)

    st.write(
        "Farklı müdahale seçeneklerinin ağ performansı "
        "ve risk üzerindeki etkileri simüle edilmektedir."
    )

    for scenario in scenarios:

        with st.container(border=True):

            st.markdown(
                f"#### 🔧 {scenario['action']}"
            )

            s1, s2, s3 = st.columns(3)

            s1.metric(
                "Ağ Yükü",
                f"%{scenario['load']:.2f}"
            )

            s2.metric(
                "Gecikme",
                f"{scenario['latency']:.2f} ms"
            )

            s3.metric(
                "Paket Kaybı",
                f"%{scenario['packet_loss']:.2f}"
            )

            st.write(
                f"Risk seviyesi: **{scenario['risk']}**"
            )

            st.write(
                f"Risk puanı: **{scenario['risk_score']}**"
            )

            if scenario["approval"] == "ENGELLENDİ":

                st.error(
                    "🚫 " + scenario["approval"]
                )

            elif scenario["approval"] == "İNSAN ONAYI GEREKLİ":

                st.warning(
                    "👤 " + scenario["approval"]
                )

            else:

                st.success(
                    "✅ " + scenario["approval"]
                )

            st.write(
                "Geri alınabilir müdahale: "
                + ("Evet" if scenario["reversible"] else "Hayır")
            )

    # ==================================================
    # 5.6 PERFORMANS KARŞILAŞTIRMASI
    # ==================================================

    st.markdown("---")

    st.markdown(
        "### 📈 Müdahale Öncesi ve Sonrası Performans"
    )

    comparison_results = compare_performance(
        station,
        scenarios
    )

    comparison_df = pd.DataFrame(
        comparison_results
    )

    st.dataframe(
        comparison_df,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 6. SİSTEM SONU
# ==================================================

st.markdown("---")

st.success(
    "NETPATH OPTIMISATION analiz süreci tamamlandı."
)

st.caption(
    "NETPATH OPTIMISATION | "
    "Yapay Zekâ Destekli Güvenli Mobil Şebeke Optimizasyonu"
)
