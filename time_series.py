import pandas as pd
import numpy as np


def generate_time_series():

    np.random.seed(42)

    base_stations = [
        "Baz İstasyonu 1",
        "Baz İstasyonu 2",
        "Baz İstasyonu 3"
    ]

    records = []

    for station in base_stations:

        load = 50

        for time_step in range(1, 31):

            load += np.random.randint(-10, 11)
            load = max(20, min(load, 100))

            signal = np.random.randint(-110, -65)
            latency = np.random.randint(20, 120)
            packet_loss = round(np.random.uniform(0, 5), 2)

            records.append({
                "time_step": time_step,
                "base_station": station,
                "load": load,
                "signal_strength": signal,
                "latency": latency,
                "packet_loss": packet_loss
            })

    return pd.DataFrame(records)


if __name__ == "__main__":

    data = generate_time_series()

    print("\nNETPATH - ZAMAN SERİSİ VERİLERİ\n")
    print(data.head(10).to_string(index=False))

    print("\nToplam ölçüm sayısı:", len(data))