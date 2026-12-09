# resposta-primeiro

Kit para reescrever um texto com a **conclusão na primeira frase** e o raciocínio depois ("answer first"). Vale para artigo, e-mail, post, slide e para o texto que você quer que uma IA consiga citar.

A ideia nasceu de um vídeo curto do TikTok em que o convidado defende que boa parte do conteúdo da internet precisa ser reescrita assim, porque a IA responde à pergunta primeiro e o leitor também lê mais o começo do que o fim. Ele atribui a técnica à McKinsey ("se eu não me engano") e cita a pesquisa de leitura em F, de Jakob Nielsen. Essas atribuições são da fala dele e não foram conferidas aqui.

## O que tem

| Arquivo | Para quê |
|---|---|
| `PROMPT.md` | Pedido pronto para a sua IA reescrever o texto |
| `confere.py` | Conferidor local (sem API): o texto abre com a resposta? |
| `exemplos/antes.md` e `depois.md` | O mesmo texto na ordem clássica e na ordem resposta-primeiro |
| `guia/index.html` | Página de apresentação |

## O processo, do início ao fim

1. 🧠 **Escreva ou cole o texto** que você quer melhorar.
2. 🤖 **Reescreva**: cole o `PROMPT.md` com o texto na sua IA (Claude Code, Codex ou chat).
3. ⚙️ **Confira**: `python3 confere.py texto-novo.md` (4 checagens do começo do texto).
4. 🧠 **Leia só o primeiro parágrafo** e pergunte: quem parar aqui já sabe o que fazer?
5. 🧠 **Publique**. Mude o título se ele ainda for um tema ("Planos de internet") em vez da resposta.

## Teste

```
python3 confere.py exemplos/antes.md    # 2 avisos
python3 confere.py exemplos/depois.md   # tudo OK
```

## Limites

- O conferidor olha a forma do começo, não a verdade do conteúdo. Número e fato precisam de fonte.
- Em texto que conta uma história ou um argumento delicado, a conclusão no início pode não ser a melhor escolha.
