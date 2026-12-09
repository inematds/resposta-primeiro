#!/usr/bin/env python3
"""confere.py: o seu texto abre com a resposta? Checagem local, sem API.

Uso: python3 confere.py texto.md        (ou: cat texto.md | python3 confere.py -)

Regras (todas olham só o começo do texto):
  1. O primeiro parágrafo tem até 60 palavras.
  2. Não abre com aquecimento ("neste texto", "vamos falar", "introdução", "antes de começar", "você já se perguntou").
  3. Aparece um número ou uma palavra de decisão (deve, use, faça, evite, não, melhor, pior, porque) nas 2 primeiras frases.
  4. Não deixa a conclusão para o fim: se existir "conclusão" como título, avisa.
Saída: lista de OK/AVISO e código 0 (tudo ok) ou 1 (algum aviso).
"""
import re
import sys

AQUECIMENTO = ["neste texto", "neste artigo", "vamos falar", "vamos ver", "introdução", "introducao",
               "antes de começar", "antes de comecar", "você já se perguntou", "voce ja se perguntou",
               "hoje eu quero", "hoje vamos", "bem-vindo", "bem vindo"]
DECISAO = ["deve", "devem", "use", "usa", "faça", "faca", "evite", "não ", "nao ", "melhor", "pior",
           "porque", "é ", "são ", "sao ", "custa", "vale", "precisa"]


def main():
    arq = sys.argv[1] if len(sys.argv) > 1 else "-"
    txt = sys.stdin.read() if arq == "-" else open(arq, encoding="utf-8").read()
    txt = re.sub(r"^---.*?---\s*", "", txt, flags=re.S)  # tira frontmatter
    blocos = [b.strip() for b in re.split(r"\n\s*\n", txt) if b.strip() and not b.strip().startswith("#")]
    if not blocos:
        print("AVISO texto vazio")
        sys.exit(1)
    primeiro = blocos[0]
    baixo = primeiro.lower()
    frases = re.split(r"(?<=[.!?])\s+", primeiro)
    inicio = " ".join(frases[:2]).lower()
    res = []
    n = len(primeiro.split())
    res.append((n <= 60, "primeiro parágrafo com %d palavras (limite 60)" % n))
    achou = [a for a in AQUECIMENTO if a in baixo[:200]]
    res.append((not achou, "abertura sem aquecimento" + (": achei %r" % achou if achou else "")))
    ok3 = bool(re.search(r"\d", inicio)) or any(d in inicio for d in DECISAO)
    res.append((ok3, "número ou palavra de decisão nas 2 primeiras frases"))
    tem_conc = bool(re.search(r"^#+\s*conclus", txt, flags=re.I | re.M))
    res.append((not tem_conc, "sem seção \"Conclusão\" no fim (a conclusão já abriu o texto)"))
    for ok, msg in res:
        print(("OK    " if ok else "AVISO ") + msg)
    sys.exit(0 if all(o for o, _ in res) else 1)


if __name__ == "__main__":
    main()
