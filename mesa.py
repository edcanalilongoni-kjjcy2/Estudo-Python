# Lista de materiais (BOM) de uma mesa
# Cada item tem: nome e quantidade necessária para 1 mesa
bom_mesa = {
    "tampo": 1,
    "pe": 4,
    "parafuso": 16,
}

quantidade_de_mesas = 10

print("Para produzir", quantidade_de_mesas, "mesas, preciso de:")

for item, qtd_por_mesa in bom_mesa.items():
    total = qtd_por_mesa * quantidade_de_mesas
    print(item, ":", total)