# Resposta primeiro

[![Resposta primeiro: a conclusão na primeira frase do seu texto](guia/assets/banner.jpg)](https://inematds.github.io/resposta-primeiro/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

**Seu leitor lê o começo. Comece pela resposta.** Quem lê na internet olha mais o começo do texto, e a conclusão
guardada para o fim não chega a quem parou antes. O Resposta primeiro é um kit grátis para quem escreve post, e-mail,
relatório ou apresentação: um pedido pronto faz a sua IA reescrever o texto com a conclusão na primeira frase, e um
conferidor pequeno checa no seu computador se o começo ficou com a resposta. O pedido funciona em qualquer chat de IA;
o conferidor precisa só do Python 3, sem internet e sem serviço pago.

## 📖 Guia de uso

Guia completo (sem nada técnico): **https://inematds.github.io/resposta-primeiro/guia/**

## Para começar sem programar

Abra o Claude Code ou o Codex numa pasta sua e cole:

```text
Leia o repositório https://github.com/inematds/resposta-primeiro (o README, o PROMPT.md e o confere.py). Me explique em linguagem simples o que é escrever com a resposta primeiro e o que o conferidor olha. Não instale nem mude nada antes do meu sim. Com o meu sim: baixe o kit numa pasta minha, rode os testes e me mostre que passaram. Depois, cada vez que eu colar um texto, reescreva seguindo as regras do PROMPT.md, sem inventar dado, rode o confere.py no texto novo e me mostre lado a lado o primeiro parágrafo antigo e o novo, explicando cada AVISO e o que mudou.
```

Quer só o pedido de reescrita, sem instalar nada? Ele está no [PROMPT.md](PROMPT.md): cole no chat da sua IA com o seu texto.

## O que ele não faz

- Não confere se o conteúdo está certo: olha a forma do começo. Número e fato precisam de fonte.
- Não garante que uma IA vai citar o seu texto, nem lugar melhor no Google.
- O conferidor conhece as palavras do português. Em texto em inglês ou espanhol, use só o pedido.
- A lista de aberturas vazias é curta. A leitura do primeiro parágrafo continua com você.
- Em história, crônica ou notícia difícil, a conclusão no começo pode não ser a melhor escolha.

## Quanto custa

O guia e o kit são gratuitos. Você só precisa ter uma IA de conversa, e cada texto reescrito gasta o limite do seu plano nela. O conferidor roda no seu computador, sem cobrança por uso. Preço da IA: confira o preço no site oficial.

- **🧠 IA:** Lê o seu texto e reescreve com a conclusão na primeira frase. No Claude Code ou no Codex, também explica o kit e instala com o seu sim. Gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O conferidor faz 4 checagens no começo do texto, e os testes mostram se ele funciona. Só pede Python 3, roda sem internet e não gasta IA.

## O que vem no kit

Este kit serve para você abrir seus textos com a conclusão, para que quem lê só o começo já saiba o que fazer. Para isso, você recebe:

**As peças principais**

- **[Pedido pronto de reescrita](PROMPT.md)**: orienta a sua IA a reescrever o texto com a conclusão na primeira frase, sem inventar dado, e a dizer o que mudou.
- **[Conferidor do começo do texto](confere.py)**: faz 4 checagens de forma em texto em português e mostra OK ou AVISO em cada uma, sem internet.

**O que vem junto**

- **[Exemplo de antes e depois](exemplos/)**: mostra o mesmo texto sobre plano de internet na ordem da escola e com a resposta primeiro.
- **[Testes do conferidor](tests/test_confere.py)**: confere, em 8 casos, se o programa dá OK e AVISO na hora certa, inclusive nos dois textos de exemplo.

---

## Instalação técnica

### Pré-requisitos

- Python 3 (só a biblioteca padrão; nenhuma dependência).
- Testado em Linux com Python 3.12, em 09/12/2026.

### Baixar

```bash
git clone https://github.com/inematds/resposta-primeiro.git
cd resposta-primeiro
```

### Conferir um texto

```bash
python3 confere.py texto.md
cat texto.md | python3 confere.py -
```

Saída de verdade, no exemplo do kit na ordem da escola:

```text
OK    primeiro parágrafo com 26 palavras (limite 60)
AVISO abertura sem aquecimento: achei ['neste texto', 'vamos falar']
AVISO número ou palavra de decisão nas 2 primeiras frases
AVISO sem seção "Conclusão" no fim (a conclusão já abriu o texto)
```

Código de saída: 0 quando as 4 checagens dão OK, 1 quando há algum AVISO.

| # | Checagem | Onde olha | Dá AVISO quando |
|---|---|---|---|
| 1 | Primeiro parágrafo curto | primeiro parágrafo (títulos `#` são pulados) | passa de 60 palavras |
| 2 | Sem aquecimento | primeiros 200 caracteres do primeiro parágrafo | aparece "neste texto", "vamos falar", "você já se perguntou", "antes de começar"… (lista `AQUECIMENTO`) |
| 3 | Número ou decisão | 2 primeiras frases | não há algarismo nem palavra inteira da lista `DECISAO` (deve, use, evite, não, contrate, basta…) |
| 4 | Sem "Conclusão" | texto inteiro | há um título Markdown que começa com "Conclus" |

Para mudar o limite de 60 palavras ou as listas, edite o começo do `confere.py`.

### Testes

```bash
python3 -m unittest discover -s tests -v
```

8 casos em `tests/test_confere.py`: texto bom (4 OK), cada uma das 4 checagens dando AVISO, texto vazio,
`exemplos/antes.md` (3 avisos) e `exemplos/depois.md` (tudo OK).

### Arquivos

| Arquivo | O que é |
|---|---|
| `PROMPT.md` | o pedido pronto para a IA reescrever o texto |
| `confere.py` | o conferidor das 4 checagens |
| `tests/test_confere.py` | os 8 testes |
| `exemplos/antes.md`, `exemplos/depois.md` | o mesmo texto na ordem da escola e com a resposta primeiro |
| `FALHAS.md` | o que já quebrou e a correção |
| `CHAMADA.md` | a chamada usada no guia, no portal e no Telegram |
| `capa/capa.png` | a capa do catálogo |
| `guia/` | a página do guia (PT, `en/`, `es/`), servida pelo GitHub Pages |

## O processo, do início ao fim

Quem faz: 🧠 você numa sessão com a IA · ⚙️ script · 🤖 `claude -p` (não usado neste kit).

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Pedir à IA que leia o kit e explique (não muda nada sem o seu sim) | colar o pedido de "Para começar sem programar" | 🧠 |
| 2 | Baixar o kit e rodar os testes | `git clone …` e `python3 -m unittest discover -s tests` | ⚙️ |
| 3 | Reescrever o texto com a resposta primeiro | colar o `PROMPT.md` + o texto na IA | 🧠 |
| 4 | Conferir o começo do texto novo | `python3 confere.py texto-novo.md` | ⚙️ |
| 5 | Ler só o primeiro parágrafo: quem parar aqui já sabe o que fazer? | — | 🧠 |
| 6 | Publicar; trocar o título se ele ainda for um tema ("Planos de internet") em vez da resposta | — | 🧠 |
| 7 | (manutenção) Publicar mudança do guia | `git push` → GitHub Pages (Actions) publica `guia/` | ⚙️ |

## Fontes

- Leitura em "F" na tela: Jakob Nielsen, [F-Shaped Pattern For Reading Web Content](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content-discovered/), Nielsen Norman Group, 2006.
- Resposta antes das razões: o Princípio da Pirâmide, que Barbara Minto criou quando era consultora da McKinsey ([barbaraminto.com](https://www.barbaraminto.com/)).
- A ideia do kit veio de um vídeo curto em que o convidado defende reescrever o conteúdo da internet nesse formato. O vídeo não fica no repositório.

**INEMA.CLUB** · https://inema.club
