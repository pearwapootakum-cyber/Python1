import requests

def get_places(province, place_type="tourist_attraction"):
    api_key = "YOUR_GOOGLE_API_KEY"
    url = f"https://maps.googleapis.com/maps/api/place/textsearch/json?query={place_type}+in+{province}&key={api_key}"
    response = requests.get(url)
    data = response.json()
    results = []
    for place in data["results"]:
        results.append({
            "name": place["name"],
            "address": place.get("formatted_address", ""),
            "rating": place.get("rating", "N/A")
        })
    return results

# ทดลองเรียก
places = get_places("เชียงใหม่")
for p in places[:5]:
    print(f"{p['name']} - {p['address']} (⭐ {p['rating']})")
