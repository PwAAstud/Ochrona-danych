import hashlib

def h24(dane:str): return hashlib.sha256(dane.encode("utf-8")).digest()[:3]

def variantV(text:str, v:int):
    lines = text.split("\n")[:13]
    for i in range(13):
        if (v>>i) & 1:
            lines[i]+=" "
    return "\n".join(lines)

with open("oryginal.txt", "r") as f:
    text = f.read()
    hDict:dict = {}
    for i in range(8192):
        hDict[h24(variantV(text, i))] = i



with open("zmieniony.txt", "r") as f:
    text = f.read()
    for i in range(8192):
        h = h24(variantV(text, i))
        machOriginal = 0
        if(h in hDict):
            if(hDict[h] == 0):machOriginal+=1
            print(f"para {hDict[h], i}, h24={h.hex()}")
            # break
        # hDict[h24(variantV(text, i))] = i
print(f"dopasowania do orginały: {machOriginal}")