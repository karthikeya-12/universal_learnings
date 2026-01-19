import json

from toon_format import decode, encode

with open(r"C:\Projects\uv_prac\utils\sample.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# data_e = encode({"name": "Karthikeya", "age": 23})
data_e = encode(data)
print(f"data encoded is {data_e = }")

data_de = decode(data_e)
print(f"data decoded is {data_de = }")
