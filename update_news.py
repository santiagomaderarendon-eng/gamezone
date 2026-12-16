import json, datetime, urllib.request, xml.etree.ElementTree as ET
URL = "https://news.google.com/rss/search?q=videojuegos+when:2d&hl=es-419&gl=CO&ceid=CO:es-419"
req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
root = ET.fromstring(urllib.request.urlopen(req, timeout=30).read())
items = [{"title": i.findtext("title"), "link": i.findtext("link")} for i in root.iter("item")][:8]
if not items:
    raise SystemExit("Sin noticias: se conserva el archivo anterior")
with open("noticias.json", "w", encoding="utf-8") as f:
    json.dump({"date": str(datetime.date.today()), "items": items}, f, ensure_ascii=False)
