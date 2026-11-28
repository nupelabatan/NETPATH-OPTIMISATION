def simulate_interventions(station):

    load = float(station["load"])
    latency = float(station["latency"])
    packet_loss = float(station["packet_loss"])

    scenarios = []

    # Mevcut durum
    scenarios.append({
        "action": "Müdahale yok",
        "load": load,
        "latency": latency,
        "packet_loss": packet_loss,
        "reversible": True
    })

    # Yük dengeleme
    scenarios.append({
        "action": "Simüle edilmiş yük dengeleme",
        "load": max(0, load - 10),
        "latency": latency + 3,
        "packet_loss": packet_loss,
        "reversible": True
    })

    # Trafik önceliklendirme
    scenarios.append({
        "action": "Simüle edilmiş trafik önceliklendirme",
        "load": load,
        "latency": max(1, latency * 0.90),
        "packet_loss": max(0, packet_loss - 0.3),
        "reversible": True
    })

    # Risk değerlendirmesi
    for scenario in scenarios:

        risk_score = 0

        if scenario["load"] > 95:
            risk_score += 3

        if scenario["latency"] > 110:
            risk_score += 3

        if scenario["packet_loss"] > 4.5:
            risk_score += 3

        if scenario["latency"] > latency:
            risk_score += 1

        if scenario["packet_loss"] > packet_loss:
            risk_score += 1

        if scenario["load"] > load:
            risk_score += 1

        if risk_score >= 3:
            risk = "YÜKSEK"
            approval = "ENGELLENDİ"

        elif risk_score >= 1:
            risk = "ORTA"
            approval = "İNSAN ONAYI GEREKLİ"

        else:
            risk = "DÜŞÜK"
            approval = "SİMÜLASYONDA DEĞERLENDİRİLEBİLİR"

        scenario["risk_score"] = risk_score
        scenario["risk"] = risk
        scenario["approval"] = approval

    return scenarios