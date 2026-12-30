"""Veri okuma, özellik çıkarma ve SoH (sağlık durumu) tahmini."""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.io import loadmat
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

RATED_AH = 2.0  # hücrelerin nominal kapasitesi
# Yalnızca deşarjın bir bölümünden çıkan özellikler. Toplam süre veya enerji
# kullanılmaz, çünkü bunlar kapasiteyi doğrudan ele verir.
FEATURES = ["sure_3v8_3v5", "sicaklik_artisi", "gerilim_500s"]


def cycle_features(data: dict) -> dict | None:
    t = np.asarray(data["Time"], dtype=float)
    v = np.asarray(data["Voltage_measured"], dtype=float)
    temp = np.asarray(data["Temperature_measured"], dtype=float)
    below_38 = np.flatnonzero(v <= 3.8)
    below_35 = np.flatnonzero(v <= 3.5)
    if len(below_38) == 0 or len(below_35) == 0 or t[-1] < 500:
        return None
    early = t <= 500
    return {
        "sure_3v8_3v5": t[below_35[0]] - t[below_38[0]],
        "sicaklik_artisi": temp[early][-1] - temp[0],
        "gerilim_500s": np.interp(500, t, v),
    }


def load_data(folder: str = "data") -> pd.DataFrame:
    rows = []
    for path in sorted(Path(folder).glob("*.mat")):
        cycles = loadmat(path, simplify_cells=True)[path.stem]["cycle"]
        number = 0
        for c in cycles:
            if c["type"] != "discharge":
                continue
            number += 1
            capacity = np.ravel(c["data"].get("Capacity", []))
            feats = cycle_features(c["data"])
            if feats is None or capacity.size != 1:
                continue
            rows.append({"pil": path.stem, "cevrim": number,
                         "soh": float(capacity[0]) / RATED_AH * 100, **feats})
    return pd.DataFrame(rows)


def predict_battery(df: pd.DataFrame, battery: str):
    """Seçilen pili hiç görmeden, diğer pillerle eğitip tahmin eder."""
    train = df[df["pil"] != battery]
    test = df[df["pil"] == battery].copy()
    model = RandomForestRegressor(n_estimators=200, min_samples_leaf=3, random_state=42)
    model.fit(train[FEATURES], train["soh"])
    test["tahmin"] = model.predict(test[FEATURES])
    mae = mean_absolute_error(test["soh"], test["tahmin"])
    baseline = mean_absolute_error(test["soh"], np.full(len(test), train["soh"].mean()))
    return test, mae, baseline
