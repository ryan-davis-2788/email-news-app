import requests
from send_email import send_email

topic = "tesla"
api_key = "9f43e37b7a7544db8aa3fae156e879d1"
url = "https://newsapi.org/v2/everything?" \
      f"q={topic}&" \
      "from=2025-12-14&sortBy=publishedAt&apiKey=" \
      "9f43e37b7a7544db8aa3fae156e879d1&language=en"

request = requests.get(url)
content = request.json()

body = ""
for article in content["articles"][:5]:
    body = "Subject: Today's news" \
           + "\n" + body + article["title"] + "\n" \
           + article["description"] \
           + "\n" + article["url"] + 2*"\n"

body = body.encode("utf-8")
send_email(body)