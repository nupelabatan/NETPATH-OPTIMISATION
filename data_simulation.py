import pandas as pd
import numpy as np

def generate_network_data():

    base_stations = [
        "Baz İstasyonu 1",
        "Baz İstasyonu 2",
        "Baz İstasyonu 3"
    ]

    data = {
        "base_station": base_stations,
        "load": np.random.randint(30, 100, 3),
        "signal_strength": np.random.randint(-110, -65, 3),
        "latency": np.random.randint(20, 120, 3),
        "packet_loss": np.round(np.random.uniform(0, 5, 3), 2)
    }

    return pd.DataFrame(data)


if __name__ == "__main__":
    network_data = generate_network_data()

    print("\nNETPATH - MOBIL SEBEKE SIMULASYONU\n")
    print(network_data.to_string(index=False))