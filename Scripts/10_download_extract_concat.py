import requests
from pathlib import Path
from zipfile import ZipFile

url = "http://localhost:8080/Materiale.zip"
response = requests.get(url)
print("Richiesta file ZIP completata")

with open("materiale.zip", "wb") as f:
    f.write(response.content)
print("File ZIP scritto su disco")

with ZipFile("materiale.zip", "r") as f:
    f.extractall("Materiale2")
print("File ZIP estratto")

folder = Path("Materiale2")
all_lines = []
for filename in folder.glob("**/*.log"):
    with open(filename, "r", encoding="latin-1") as f:
        lines = f.readlines()
        all_lines += lines

print(f"Lette {len(all_lines)} righe")

with open("Full_log.txt", "w") as f:
    f.writelines(all_lines)

print("File contenete tutte le righe creato")

