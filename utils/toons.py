import json

import yaml
from omegaconf import OmegaConf
from toon_format import decode, encode

with open(r"C:\Projects\uv_prac\utils\sample.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# data_e = encode({"name": "Karthikeya", "age": 23})
data_e = encode(data)
print(f"data encoded is {data_e = }")

data_de = decode(data_e)
print(f"data decoded is {data_de = }")
print("\n\n\n\n", "__ " * 45)

with open(r"C:\Projects\uv_prac\config\config.yaml", "r") as file:
    config = yaml.safe_load(file)

print(config.get("API_KEY", "Not found"))
print(config.get("db", None).get("password", "Not found"))

cfg = OmegaConf.load(r"C:\Projects\uv_prac\config\config.yaml")
print(cfg.API_KEY)
print(cfg.db.password)
print(cfg.system_prompt)
