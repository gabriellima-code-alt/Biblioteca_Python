import json
import os
from livro import Livro

ARQUIVO = "livros.json"

def carregar():
    if not os.path.exists(ARQUIVO):
        return [] 
    
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        dados = json.load(f)
        return [Livro.from_dict(d) for d in dados]
    
def salvar(livros):
   
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        
        json.dump([l.to_dict() for l in livros], f, indent=4, ensure_ascii=False)