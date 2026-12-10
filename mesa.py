bom_mesa = {
    "tampo":    (1,  "UN", "Teste"),
    "pe":       (4,  "UN", "Teste"),
    "parafuso": (16, "UN", "Nenhum"),
}

estoque = {
    "tampo": 3,
    "pe": 10,
    "parafuso": 100,
}

quantidade_de_mesas = 10

print("Para produzir", quantidade_de_mesas, "mesas:")

for item , (cod,unidade, tratamento) in bom_mesa.items():
    print("O item ",item," possui ",unidade," para o tratamento ",tratamento,"e cod ",cod)
