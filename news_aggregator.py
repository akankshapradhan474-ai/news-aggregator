import requests
import json

API_KEY = "YOUR_API_KEY"

url = "https://newsapi.org/v2/top-headlines?country=in&apiKey=" + API_KEY

res = requests.get(url)
data = res.json()

news_list = []

for a in data["articles"][:5]:
    news = {
        "title": a["title"],
        "source": a["source"]["name"]
    }
    news_list.append(news)import requests
import json
import pandas as pd

API_KEY = "YOUR_API_KEY_HERE"
BASE_URL = "https://newsapi.org/v2/top-headlines"

def fetch_news(keyword=None):
    params = {
        "apiKey": API_KEY,
        "language": "en",
        "pageSize": 10
    }

    if keyword:
        params["q"] = keyword

    response = requests.get(BASE_URL, params=params)
    data = response.json()

    articles = data["articles"]

    news_list = []

    for a in articles:
        news = {
            "title": a["title"],
            "source": a["source"]["name"],
            "date": a["publishedAt"],
            "url": a["url"]
        }
        news_list.append(news)

    return news_list


def save_json(news):
    with open("news.json", "w") as f:
        json.dump(news, f, indent=4)
    print("✅ News saved to news.json")


def export_csv(news):
    df = pd.DataFrame(news)
    df.to_csv("news.csv", index=False)
    print("✅ News exported to news.csv")


def main():
    while True:
        print("\n--- News Aggregator CLI ---")
        print("1. Fetch latest news")
        print("2. Fetch news by keyword")
        print("3. Save to JSON")
        print("4. Export to CSV")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            news = fetch_news()
            for i, n in enumerate(news, 1):
                print(f"{i}. {n['title']} ({n['source']})")

        elif choice == "2":
            keyword = input("Enter keyword: ")
            news = fetch_news(keyword)
            for i, n in enumerate(news, 1):
                print(f"{i}. {n['title']} ({n['source']})")

        elif choice == "3":
            save_json(news)

        elif choice == "4":
            export_csv(news)

        elif choice == "5":
            print("Bye 👋")
            break

        else:
            print("Invalid choice")


main()
    print(f"- {a['title']} ({a['source']['name']})")

with open("news.json", "w") as f:
    json.dump(news_list, f, indent=4)

print("News saved in news.json")