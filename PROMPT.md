# Pedido pronto: reescrever com a resposta primeiro

Cole no Claude Code, no Codex ou em qualquer chat, junto com o seu texto:

```
Reescreva o texto abaixo no formato "resposta primeiro".

Regras:
1. A primeira frase é a conclusão: o que o leitor deve fazer ou saber, com o número ou a decisão principal.
2. O primeiro parágrafo tem até 60 palavras e nenhum aquecimento ("neste texto", "hoje vamos falar").
3. Depois da conclusão, explique o raciocínio em blocos curtos, cada um com um título que responde "por quê?" ou "e se?".
4. Não tem seção "Introdução" nem "Conclusão". A conclusão já abriu o texto.
5. Não invente dado novo. Se faltar informação para concluir, diga isso na primeira frase.
6. Entregue o texto reescrito e, no fim, uma linha: "O que mudou: ...".

Texto:
<cole aqui>
```

Depois confira: `python3 confere.py texto-novo.md`.
