import requests

api_key = "9f43e37b7a7544db8aa3fae156e879d1"
url = "https://newsapi.org/v2/everything?q=tesla&" \
      "from=2025-12-14&sortBy=publishedAt&apiKey=" \
      "9f43e37b7a7544db8aa3fae156e879d1"

request = requests.get(url)
content = request.json()
for article in content["articles"]:
    print(article["title"])
    print(article["description"])
