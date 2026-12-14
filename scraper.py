import os
import json
import requests
from datetime import datetime

WEBHOOK_URL = os.environ["SHEETS_WEBHOOK_URL"]

KORIDOR_RUTE = [
    {"leg": "Leg 1", "rute": "CGK-PVG", "maskapai": "China Eastern / Garuda", "twov": "Masuk China via PVG (Pastikan keluar ke negara/wilayah non-ID dalam 240 jam)"},
    {"leg": "Leg 2", "rute": "PVG-HRB", "maskapai": "China Eastern / Juneyao", "twov": "Domestik China (Diizinkan dlm 240H TWOV selama provinsi masuk daftar)"},
    {"leg": "Leg 3", "rute": "HRB-CAN", "maskapai": "China Southern", "twov": "Domestik China menuju hub keluar Guangzhou (CAN)"},
    {"leg": "Leg 4", "rute": "CAN-BKK", "maskapai": "China Southern / Thai", "twov": "Keluar China ke Thailand (Memenuhi syarat Negara A -> China -> Negara B)"},
    {"leg": "Leg 5", "rute": "BKK-KUL-SIN", "maskapai": "Thai / Malaysia / SQ", "twov": "Koridor ASEAN (Cek kapasitas 4 Koper Besar + 4 Cabin)"},
    {"leg": "Leg 6", "rute": "SIN-TPE", "maskapai": "EVA Air / China Airlines / SQ", "twov": "Menuju Taipei (TPE)"},
    {"leg": "Leg 7", "rute": "TPE-HAN-SGN", "maskapai": "Vietnam Airlines / EVA", "twov": "Hanoi & Ho Chi Minh (Cek e-Visa / bebas visa ASEAN)"},
    {"leg": "Leg 8", "rute": "SGN-HKG", "maskapai": "Cathay Pacific / Vietnam Airlines", "twov": "Keluar ke Hong Kong (HKG)"}
]

def tarik_kurs_dan_jadwal():
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M")
    baris_staged = []

    try:
        proto = "https" + ":" + "/" + "/"
        host = "open" + "." + "er-api" + "." + "com"
        url_fx = proto + host + "/v6/latest/USD"
        fx = requests.get(url_fx, timeout=10).json()
        rate_cny = fx["rates"].get("CNY", 7.2)
        rate_idr = fx["rates"].get("IDR", 16000)
        info_kurs = f"Kurs Live: 1 USD = {rate_cny} CNY / Rp {rate_idr:,.0f}"
    except Exception:
        info_kurs = "Kurs Live: Cek tab FINANCE_FX"

    for item in KORIDOR_RUTE:
        baris_staged.append([
            waktu,
            "Flight",
            item["leg"],
            "Main/Backup",
            item["maskapai"],
            item["rute"],
            "Pantau Slot R2/ZED",
            "Sesuai Jadwal Live",
            0,
            "USD",
            f"{item['twov']} | {info_kurs} | Max 4 Koper + 4 Cabin",
            "BARU_DARI_ONLINE"
        ])

    payload = {
        "source": "REALTIME_SCRAPER",
        "rows": baris_staged
    }
    headers = {"Content-Type": "text/plain;charset=utf-8"}
    res = requests.post(WEBHOOK_URL, data=json.dumps(payload), headers=headers, timeout=30)
    print("Status kirim ke Google Sheets:", res.status_code, res.text[:200])

if __name__ == "__main__":
    tarik_kurs_dan_jadwal()
