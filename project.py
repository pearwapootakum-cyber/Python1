import requests
import random

# —‑ ข้อมูลพื้นฐาน —‑
travel_places = {
    "กรุงเทพมหานคร": ["วัดพระแก้ว", "ตลาดน้ำดำเนินสะดวก", "SkyWalk King Power Mahanakhon"],
    "เชียงใหม่": ["วัดพระธาตุดอยสุเทพ", "ม่อนแจ่ม", "บ้านแม่กำปอง"],
    "ภูเก็ต": ["หาดป่าตอง", "แหลมพรหมเทพ", "เมืองเก่าภูเก็ต"]
    # … คุณสามารถเพิ่มจังหวัดอื่น ๆ ได้ตามต้องการ …
}

movies = {
    "แอคชั่น": ["Avengers Endgame", "Fast & Furious 9", "John Wick 3"],
    "โรแมนติก": ["Crazy Rich Asians", "The Notebook", "La La Land"],
    "แฟนตาซี": ["Harry Potter and the Sorcerer’s Stone", "The Lord of the Rings", "Fantastic Beasts"]
}

recipes = {
    "อาหาร": {
        "ผัดไทย": "สูตร: เส้นผัดไทย + ถั่วงอก + กุ้ง + ไข่… (ดำเนินการต่อ…)",
        "สปาเก็ตตี้คาร์โบนาร่า": "สูตร: เส้นสปาเก็ตตี้ + ไข่ + เบคอน + ครีม… (ดำเนินการต่อ…)"
    },
    "ขนม": {
        "เค้กช็อกโกแลต": "สูตร: แป้ง + น้ำตาล + ช็อกโกแลตละลาย + ไข่… (ดำเนินการต่อ…)",
        "คุกกี้เนย": "สูตร: แป้งสาลี + เนย + น้ำตาล + ช็อกชิพ… (ดำเนินการต่อ…)"
    }
}

outdoor_activities = {
    "วัยรุ่น": ["ท่องเที่ยว", "กินข้าว", "เดินเล่น"],
    "ผู้ใหญ่/ครอบครัว": ["ท่องเที่ยว", "กินข้าว", "เดินเล่น"],
    "ผู้สูงอายุ": ["เดินเล่น", "กินข้าว", "ท่องเที่ยวเบาๆ"]
}

indoor_activities = {
    "วัยรุ่น": ["ดูหนัง", "ทำอาหาร/ขนม", "พักผ่อน"],
    "ผู้ใหญ่/ครอบครัว": ["ดูหนัง", "ทำอาหาร/ขนม", "พักผ่อน"],
    "ผู้สูงอายุ": ["ดูหนัง", "พักผ่อน", "ทำอาหารง่ายๆ"]
}

# —‑ ฟังก์ชันช่วยเหลือ —‑
def get_age_group(age):
    if 10 <= age <= 25:
        return "วัยรุ่น"
    elif 26 <= age <= 50:
        return "ผู้ใหญ่/ครอบครัว"
    else:
        return "ผู้สูงอายุ"

def fetch_weather_description(province, api_key):
    # สมมุติใช้ชื่อจังหวัดเป็น city parameter
    url = f"http://api.openweathermap.org/data/2.5/weather?q={province},TH&appid={api_key}&units=metric"
    try:
        res = requests.get(url, timeout=5)
        data = res.json()
        description = data["weather"][0]["main"]  # ตัวอย่าง: "Rain", "Clear", "Clouds"
        return description
    except Exception as e:
        print("ไม่สามารถดึงสภาพอากาศได้:", e)
        return None

def choose_activity(age_group, weather_desc):
    # ถ้าฝนตก หรือมี "Rain" => ทำกิจกรรมในบ้าน
    if weather_desc is not None and ("Rain" in weather_desc or "Drizzle" in weather_desc):
        return random.choice(indoor_activities[age_group])
    else:
        # อากาศดีหรือไม่ทราบ => นอกบ้าน
        return random.choice(outdoor_activities[age_group])

# —‑ โปรแกรมหลัก —‑
def main():
    api_key = input("กรุณาใส่ API Key ของ OpenWeatherMap: ").strip()
    age = int(input("กรอกอายุของคุณ: ").strip())
    budget = input("คุณมีงบประมาณประมาณเท่าไร (บาท): ").strip()
    province = input("คุณอยู่จังหวัดอะไร (พิมพ์ชื่อเต็ม): ").strip()
    weather_desc = fetch_weather_description(province, api_key)
    
    age_group = get_age_group(age)
    activity = choose_activity(age_group, weather_desc)
    
    print(f"\nกลุ่มอายุของคุณ: {age_group}")
    print(f"สภาพอากาศที่ตรวจสอบ: {weather_desc}")
    print(f"กิจกรรมที่แนะนำวันนี้: {activity}")
    
    if activity == "ท่องเที่ยว":
        places = travel_places.get(province)
        if places:
            place = random.choice(places)
            print(f"แนะนำสถานที่: {place} (จังหวัด {province})")
        else:
            print("ขออภัย ไม่มีข้อมูลสถานที่ในจังหวัดนี้ ให้ลองจังหวัดอื่นหรือเพิ่มข้อมูล")
    elif activity == "ดูหนัง":
        genre = input("คุณชอบหนังแนวไหน? (แอคชั่น/โรแมนติก/แฟนตาซี): ").strip()
        movie = random.choice(movies.get(genre, ["หนังทั่วไป"]))
        print(f"แนะนำให้ดู: {movie}")
    elif activity == "ทำอาหาร/ขนม":
        type_food = input("คุณอยากทำอาหารหรือขนม? (อาหาร/ขนม): ").strip()
        menu = random.choice(list(recipes[type_food].keys()))
        print(f"ลองทำ: {menu}")
        print(recipes[type_food][menu])
    else:
        print("พักผ่อนตามอัธยาศัย — ขอให้มีวันที่ดีนะครับ!")

if __name__ == "__main__":
    main()
