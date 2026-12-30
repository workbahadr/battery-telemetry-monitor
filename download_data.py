"""NASA batarya .mat dosyalarını data/ klasörüne indirir (GitHub'daki bir kopyadan)."""
from pathlib import Path
from urllib.request import urlretrieve

BASE = ("https://raw.githubusercontent.com/krithicswaroopan/"
        "Lithium-ion_battery_SOH_Prediction/HEAD/data/NASA_batteries_1/")

Path("data").mkdir(exist_ok=True)
for name in ["B0005", "B0006", "B0007", "B0018"]:
    print("İndiriliyor:", name)
    urlretrieve(BASE + name + ".mat", f"data/{name}.mat")
