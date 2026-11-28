import pandas as pd

from data_simulation import generate_network_data
from network_analysis import analyze_network
from safe_decision import make_safe_decision
from prediction_model import station_models
from uncertainty_analysis import calculate_uncertainty


# 1. Yeni sentetik ag verilerini olustur
network_data = generate_network_data()

# 2. Ag verilerini analiz et
analysis_results = analyze_network(network_data)


print("\n========== NETPATH OPTIMISATION ==========")

print("\nSEBEKE VERILERI:\n")
print(network_data.to_string(index=False))


print("\n========== GUVENLI KARAR ANALIZI ==========\n")


# 3. Her baz istasyonunu ayri degerlendir
for result in analysis_results:

    station_name = result["base_station"]

    station = network_data[
        network_data["base_station"] == station_name
    ].iloc[0]

    # Istasyona ait modeli al
    model = station_models[station_name]["model"]

    # Guncel sentetik olcumu modelin bekledigi formata getir
    sample = pd.DataFrame([{
        "time_step": 31,
        "signal_strength": station["signal_strength"],
        "latency": station["latency"],
        "packet_loss": station["packet_loss"]
    }])

    # Tahmin belirsizligini hesapla
    uncertainty_result = calculate_uncertainty(model, sample)

    # Guvenli karar uret
    decision_result = make_safe_decision(
        station,
        result,
        uncertainty_result
    )

    print("BAZ ISTASYONU:", station_name)
    print("DURUM:", result["status"])
    print("RISK SEVIYESI:", decision_result["risk"])
    print("GUVENLI KARAR:", decision_result["decision"])
    print("TAHMIN:", uncertainty_result["prediction"])
    print("BELIRSIZLIK:", uncertainty_result["uncertainty"])
    print("BELIRSIZLIK SEVIYESI:", uncertainty_result["level"])

    if result["problems"]:
        print("TESPIT EDILEN SORUNLAR:")
        for problem in result["problems"]:
            print("-", problem)
    else:
        print("TESPIT EDILEN SORUN: YOK")

    print("------------------------------------------")


print("\n========== NETPATH ANALIZI TAMAMLANDI ==========")