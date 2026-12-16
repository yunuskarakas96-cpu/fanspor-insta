"""Rakip kanal analizi: handle -> son Shorts/videolar, izlenme, beğeni, yorum, süre, başlık, açıklama başı."""
import os, sys, json, re, requests
sys.path.insert(0, os.path.dirname(__file__))
from youtube import erisim_anahtari
tok = erisim_anahtari(); H = {"Authorization": f"Bearer {tok}"}
G = "https://www.googleapis.com/youtube/v3/"
handle = os.environ["RAKIP"].lstrip("@")
k = requests.get(G + "channels", params={"part": "snippet,statistics,contentDetails", "forHandle": "@" + handle}, headers=H, timeout=30).json()
if not k.get("items"):
    s = requests.get(G + "search", params={"part": "snippet", "q": handle, "type": "channel", "maxResults": 5}, headers=H, timeout=30).json()
    print("ARAMA", json.dumps([(i["snippet"]["channelTitle"], i["id"]["channelId"]) for i in s.get("items", [])], ensure_ascii=False))
    cid = s["items"][0]["id"]["channelId"]
    k = requests.get(G + "channels", params={"part": "snippet,statistics,contentDetails", "id": cid}, headers=H, timeout=30).json()
c = k["items"][0]
print("KANAL", c["snippet"]["title"], c["snippet"].get("customUrl"), json.dumps(c["statistics"]), c["snippet"].get("publishedAt"))
up = c["contentDetails"]["relatedPlaylists"]["uploads"]
ids, tok2 = [], None
while len(ids) < 100:
    p = requests.get(G + "playlistItems", params={"part": "contentDetails", "playlistId": up, "maxResults": 50, **({"pageToken": tok2} if tok2 else {})}, headers=H, timeout=30).json()
    ids += [i["contentDetails"]["videoId"] for i in p.get("items", [])]
    tok2 = p.get("nextPageToken")
    if not tok2: break
out = []
for i in range(0, len(ids), 50):
    v = requests.get(G + "videos", params={"part": "snippet,statistics,contentDetails", "id": ",".join(ids[i:i+50])}, headers=H, timeout=30).json()
    for x in v.get("items", []):
        st = x["statistics"]
        out.append({"id": x["id"], "t": x["snippet"]["publishedAt"][:10], "sure": x["contentDetails"]["duration"],
                    "izl": int(st.get("viewCount", 0)), "beg": int(st.get("likeCount", 0)), "yor": int(st.get("commentCount", 0)),
                    "baslik": x["snippet"]["title"], "acik": x["snippet"].get("description", "")[:220].replace("\n", " "),
                    "etiket": x["snippet"].get("tags", [])[:8]})
for o in out:
    print("V", json.dumps(o, ensure_ascii=False))
