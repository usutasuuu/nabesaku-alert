import requests
import os

KEYWORD = "なべさく"
WEBHOOK = os.environ["DISCORD_WEBHOOK"]

url = "https://r.jina.ai/https://x.com/search?q=" + KEYWORD

res = requests.get(url).text

if KEYWORD in res:
    requests.post(
        WEBHOOK,
        json={"content": f"🚨💓 なべさく警報 💓🚨\n見つけた！\nhttps://x.com/search?q={KEYWORD}"}
    )
