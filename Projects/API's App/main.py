import requests
query=input("Enter the topic you want to search: ")
api="eac7fc31720c426ba46b2e7495ea1e77"
url = f"https://newsapi.org/v2/everything?q={query}&from=2025-10-08&sortBy=publishedAt&apiKey={api}"
print(url)
r=requests.get(url)
# Articles is a list of dictonaries 
data=r.json()
articles=data["articles"]
for index,article in enumerate(articles):
    print(f"{index+1}.")
    print(article["title"])
    print(article["description"])
    print(article["url"])
    print("--------------------------------------------------\n")
