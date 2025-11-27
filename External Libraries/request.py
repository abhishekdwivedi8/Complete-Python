import requests
r=requests.get('https://httpbin.org/get')
print(r.text)
with open("External Libraries/dev100x.txt","w") as f:
    f.write(r.text)

# Post requests a liitle bit complicated than get requests
