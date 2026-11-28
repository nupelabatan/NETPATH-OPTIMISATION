def analyze_network(data):

    results = []

    for index, station in data.iterrows():

        problems = []

        if station["load"] > 80:
            problems.append("Yuksek baz istasyonu yogunlugu")

        if station["signal_strength"] < -100:
            problems.append("Zayif sinyal")

        if station["latency"] > 80:
            problems.append("Yuksek gecikme")

        if station["packet_loss"] > 3:
            problems.append("Yuksek paket kaybi")

        if problems:
            status = "SORUN TESPIT EDILDI"
        else:
            status = "NORMAL"

        results.append({
            "base_station": station["base_station"],
            "status": status,
            "problems": problems
        })

    return results