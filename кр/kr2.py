import requests

result = []
for page in range(1, 206):
    url = (
        f"https://catalog.onliner.by/sdapi/catalog.api/search/dram?limit=30&page={page}"
    )
    responce = requests.get(url)
    print("str ", page, responce.status_code)
    data = responce.json()
    for item in data["products"]:
        if item["prices"]:
            desc = item["description"]
            if "ГБ" in desc:
                name = item["full_name"]
                price = float(item["prices"]["price_min"]["amount"])
                volume = int(desc.split()[0])
                gb = round(price / volume, 2)
                result.append((gb, name, price))
result.sort()
for item in result[:10]:
    print(f"{item[0]} - {item[1]} цена {item[2]}")
