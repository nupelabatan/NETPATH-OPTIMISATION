
def make_safe_decision(station, analysis_result, uncertainty_result):

    # 1. Mevcut ağ değerlerini al
    load = float(station["load"])
    signal = float(station["signal_strength"])
    latency = float(station["latency"])
    packet_loss = float(station["packet_loss"])

    problems = analysis_result.get("problems", [])

    if not isinstance(problems, list):
        problems = []

    # 2. Tahmin belirsizliğini kontrol et
    uncertainty_level = (
        uncertainty_result.get("level", "BILINMIYOR")
        .strip()
        .upper()
    )

    risk_score = 0
    reasons = []

    # 3. Ağ yükü değerlendirmesi
    if load >= 95:
        risk_score += 3
        reasons.append("Ağ yükü kritik seviyede.")

    elif load >= 85:
        risk_score += 2
        reasons.append("Ağ yükü yüksek.")

    elif load >= 75:
        risk_score += 1
        reasons.append("Ağ yükünde artış gözlemlendi.")

    # 4. Sinyal gücü değerlendirmesi
    if signal < -110:
        risk_score += 3
        reasons.append("Sinyal gücü kritik seviyede.")

    elif signal < -105:
        risk_score += 2
        reasons.append("Sinyal gücü zayıf.")

    # 5. Gecikme değerlendirmesi
    if latency > 110:
        risk_score += 3
        reasons.append("Ağ gecikmesi kritik seviyede.")

    elif latency > 80:
        risk_score += 2
        reasons.append("Ağ gecikmesi yüksek.")

    # 6. Paket kaybı değerlendirmesi
    if packet_loss > 4.5:
        risk_score += 3
        reasons.append("Paket kaybı kritik seviyede.")

    elif packet_loss > 2:
        risk_score += 2
        reasons.append("Paket kaybı yüksek.")

    # 7. Ağ analizinden gelen sorunlar
    if problems:
        risk_score += min(len(problems), 2)

        for problem in problems:
            reasons.append(problem)

    # 8. Tahmin belirsizliğinin risk puanına etkisi
    if uncertainty_level == "YUKSEK":
        risk_score += 3
        reasons.append(
            "Yapay zekâ tahmin belirsizliği yüksek."
        )

    elif uncertainty_level == "ORTA":
        risk_score += 1
        reasons.append(
            "Tahmin güvenilirliği için ek değerlendirme gerekli."
        )

    elif uncertainty_level == "BILINMIYOR":
        risk_score += 2
        reasons.append(
            "Tahmin belirsizliği bilinmiyor; güvenilirlik doğrulanamadı."
        )

    # 9. Kritik ağ koşullarını belirle
    critical_network = (
        load >= 95
        or signal < -110
        or latency > 110
        or packet_loss > 4.5
    )

    # 10. Güvenli karar mekanizması
    if uncertainty_level == "YUKSEK":

        decision = "OTOMATİK MÜDAHALEYİ DURDUR - İNSAN ONAYI"
        risk = "YUKSEK"

    elif uncertainty_level == "BILINMIYOR":

        decision = "OTOMATİK MÜDAHALE YOK - DAHA FAZLA VERİ GEREKLİ"
        risk = "YUKSEK"

    elif critical_network:

        decision = "KRİTİK DURUM - İNSAN ONAYINA GÖNDER"
        risk = "YUKSEK"

    elif risk_score >= 5:

        decision = "MÜDAHALE ÖNCESİ İNSAN ONAYI GEREKLİ"
        risk = "YUKSEK"

    elif uncertainty_level == "ORTA":

        decision = "DAHA FAZLA VERİ İSTE - OTOMATİK MÜDAHALE YAPMA"
        risk = "ORTA"

    elif risk_score >= 2:

        decision = "SADECE KONTROLLÜ SİMÜLASYONDA DEĞERLENDİR"
        risk = "ORTA"

    elif not problems:

        decision = "MÜDAHALE GEREKMİYOR - MEVCUT DURUMU KORU"
        risk = "DUSUK"

    else:

        decision = "AĞI İZLE - YENİ VERİLERİ BEKLE"
        risk = "DUSUK"

    # 11. Karar sonuçlarını döndür
    if not reasons:
        reasons.append(
            "Kritik bir ağ sorunu veya yüksek risk göstergesi bulunmadı."
        )

    return {
        "decision": decision,
        "risk": risk,
        "risk_score": risk_score,
        "reason": reasons,
        "uncertainty_level": uncertainty_level
    }
