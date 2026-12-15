# 發布：python publish.py <新版本>，重算 SHA-256 並更新 version.json，推送前請人工確認
import hashlib,json,sys,os
v=sys.argv[1] if len(sys.argv)>1 else "1.3.0"
sha=hashlib.sha256(open("index.html","rb").read()).hexdigest()
json.dump({"appVersion":v,"dataVersion":"2026.12.15","sha256":sha,"sizeKB":round(os.path.getsize("index.html")/1024,1)},open("version.json","w"),ensure_ascii=False,indent=2)
print("version.json updated",v,sha)
