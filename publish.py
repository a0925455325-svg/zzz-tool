# 發布：python publish.py <新版本> [更新說明]
# 注意：version.json 的 sha256 必須是 data.json 的雜湊（舊版 checkUpdate 拿它驗 data.json），
# index.html 的雜湊另放 appSha256。推送前請人工確認。
import hashlib, json, sys, os
from datetime import datetime
from zoneinfo import ZoneInfo
v = sys.argv[1] if len(sys.argv) > 1 else "1.5.1"
notes = sys.argv[2] if len(sys.argv) > 2 else ""
data_sha = hashlib.sha256(open("data.json", "rb").read()).hexdigest()
app_sha = hashlib.sha256(open("index.html", "rb").read()).hexdigest()
json.dump({
    "appVersion": v,
    "dataVersion": "2026.12.15",
    "minAppVersion": "1.0.0",
    "sizeKB": round(os.path.getsize("index.html") / 1024, 1),
    "sha256": data_sha,
    "appSha256": app_sha,
    "publishedAt": datetime.now(ZoneInfo("Asia/Taipei")).isoformat(timespec="seconds"),
    "notes": notes,
}, open("version.json", "w"), ensure_ascii=False, indent=2)
print("version.json updated", v, "data sha256", data_sha)
