def compare_performance(before, scenarios):
    """
    Müdahale öncesindeki istasyon değerlerini, her simülasyon senaryosunun
    müdahale sonrası değerleriyle karşılaştırır.

    Parametreler:
        before: İstasyonun müdahale öncesi verileri (dict veya pandas Series).
        scenarios: simulate_interventions(station) fonksiyonundan gelen liste.

    Dönüş:
        Streamlit'te pandas.DataFrame'e çevrilebilecek karşılaştırma satırları.
    """

    metrics = {
        "Yük": "load",
        "Gecikme": "latency",
        "Paket kaybı": "packet_loss"
    }

    comparison_results = []

    for index, scenario in enumerate(scenarios, start=1):
        scenario_name = (
    scenario.get("action")
    or scenario.get("name")
    or scenario.get("scenario")
    or f"Senaryo {index}"
)

        row = {"Senaryo": scenario_name}

        for display_name, key in metrics.items():
            before_value = float(before[key])
            after_value = float(scenario[key])

            difference = round(after_value - before_value, 2)

            if before_value != 0:
                percentage_change = round(
                    (difference / before_value) * 100, 2
                )
            else:
                percentage_change = None

            row[f"{display_name} - Önce"] = round(before_value, 2)
            row[f"{display_name} - Sonra"] = round(after_value, 2)
            row[f"{display_name} - Fark"] = difference
            row[f"{display_name} - Değişim (%)"] = percentage_change

        comparison_results.append(row)

    return comparison_results