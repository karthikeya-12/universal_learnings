from toon_format import decode, encode

data_e = encode({"name": "Karthikeya", "age": 23})
print(f"data encoded is {data_e = }")

data_de = decode(data_e)
print(f"data decoded is {data_de = }")
