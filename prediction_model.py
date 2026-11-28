
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from time_series import generate_time_series
from uncertainty_analysis import calculate_uncertainty


# 1. Zaman serisi verilerini oluştur
data = generate_time_series()

# 2. Modelleri sakla
station_models = {}

print("\n===== NETPATH İSTASYON BAZLI TAHMİN =====")

# 3. Her baz istasyonu için ayrı model eğit
stations = data["base_station"].unique()

for station_name in stations:

    print("\n--------------------------------")
    print("BAZ İSTASYONU:", station_name)
    print("--------------------------------")

    station_data = data[
        data["base_station"] == station_name
    ].copy()

    X = station_data[
        ["time_step", "signal_strength", "latency", "packet_loss"]
    ]

    y = station_data["load"]

    # İlk 24 ölçüm eğitim, son 6 ölçüm test
    X_train = X.iloc[:24]
    X_test = X.iloc[24:]

    y_train = y.iloc[:24]
    y_test = y.iloc[24:]

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    # Test tahminleri
    predictions = model.predict(X_test)

    # MODEL BAŞARI METRİKLERİ
    mae = mean_absolute_error(y_test, predictions)

    rmse = mean_squared_error(
        y_test,
        predictions
    ) ** 0.5

    r2 = r2_score(y_test, predictions)

    # Test verisinin ilk ölçümü için belirsizlik
    sample = X_test.iloc[[0]]

    uncertainty = calculate_uncertainty(
        model,
        sample
    )

    # Model bilgilerini sakla
    station_models[station_name] = {
        "model": model,
        "mae": mae,
        "rmse": rmse,
        "r2": r2,
        "uncertainty": uncertainty
    }

    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))
    print("R2:", round(r2, 3))

    print("Tahmin:", uncertainty["prediction"])
    print("Belirsizlik:", uncertainty["uncertainty"])
    print("Belirsizlik seviyesi:", uncertainty["level"])


print("\n===== NETPATH TAHMİN TAMAMLANDI =====")
print("İŞLENEN İSTASYON SAYISI:", len(station_models))
print("İSTASYONLAR:", list(station_models.keys()))
