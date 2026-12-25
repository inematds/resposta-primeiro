# Answer first

[![Answer first: put the conclusion in the first sentence](guia/assets/banner-en.jpg)](https://inematds.github.io/resposta-primeiro/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

**Your reader sees the opening. Start with the answer.** People reading online pay more attention to the start of a text. If the conclusion is at the end, anyone who stops early misses it.

Answer first is a free kit for writing posts, emails, reports, and presentations. A ready-to-use prompt asks your AI to rewrite the text with the conclusion in the first sentence. A small checker runs on your computer and checks whether the opening gives the answer. The prompt works in any AI chat. The checker needs only Python 3 and works offline for free.

## 📖 User guide

[Read the full guide for non-technical users](https://inematds.github.io/resposta-primeiro/guia/en/).

## Get started without coding

Open Claude Code or Codex in a folder of your choice and paste this prompt.

```text
Read the repository at https://github.com/inematds/resposta-primeiro (the README, PROMPT.md, and confere.py). Explain in plain language what it means to put the answer first and what the checker looks for. Wait for my approval before installing or changing anything. Once I approve, download the kit into a folder of mine, run the tests, and show me that they passed. Then, each time I paste a text, rewrite it using the rules in PROMPT.md. Use only the facts and figures in the original. Run confere.py on the rewritten text and show me the old and new first paragraphs side by side. Explain each AVISO and what changed. The checker only works with Portuguese text. For any other language, use only the rules in PROMPT.md and check the first paragraph by hand.
```

If you only want the rewrite prompt, paste it into your AI chat with your text. [PROMPT.md](PROMPT.md) (in Portuguese).

## What it doesn't do

- The checker looks at how the text opens. Verify numbers and facts against their sources.
- AI citations and higher Google rankings are outside the kit’s scope.
- The checker recognizes Portuguese words. For English or Spanish text, use the prompt alone.
- The list of filler phrases is short. Read the first paragraph yourself, too.
- Stories, personal essays, and sensitive news stories may work better with the conclusion later in the text.

## How much it costs

The guide and the kit are free. All you need is an AI chat, and each rewrite uses part of your plan's limit there. The checker runs on your computer, with no charge per use. AI pricing: check the price on the official website.

- **🧠 AI:** Reads your text and rewrites it with the conclusion in the first sentence. In Claude Code or Codex, it also explains the kit and installs it once you say yes. Uses your plan's limit.
- **⚙️ Software, no AI:** The checker runs 4 checks on the start of the text, and the tests show whether it works. It only needs Python 3, runs without an internet connection, and doesn't use any AI.

## What’s in the kit

This kit helps you open your writing with the conclusion, so readers who only read the beginning already know what to do. Here’s what you get:

**The main pieces**

- **[Ready-made rewrite prompt (in Portuguese)](PROMPT.md)**: tells your AI to rewrite the text with the conclusion in the first sentence, without making up facts, and to say what changed.
- **[Checker for the start of the text](confere.py)**: runs 4 format checks on text in Portuguese and prints OK or AVISO for each one, without an internet connection.

**What else is included**

- **[Before-and-after example](exemplos/)**: shows the same text about internet plans in the order you learned at school and with the answer first.
- **[Checker tests](tests/test_confere.py)**: check, in 8 cases, that the program prints OK and AVISO at the right times, including on the two example texts.

---

## Technical installation

### Prerequisites

- Python 3. The checker uses only the standard library.
- Tested on Linux with Python 3.12 on December 9, 2026.

### Download

```bash
git clone https://github.com/inematds/resposta-primeiro.git
cd resposta-primeiro
```

### Check a text

```bash
python3 confere.py texto.md
cat texto.md | python3 confere.py -
```

The program responds in Portuguese. Here is the actual output for the kit’s example written in traditional school essay order.

```text
OK    primeiro parágrafo com 26 palavras (limite 60)
AVISO abertura sem aquecimento: achei ['neste texto', 'vamos falar']
AVISO número ou palavra de decisão nas 2 primeiras frases
AVISO sem seção "Conclusão" no fim (a conclusão já abriu o texto)
```

The exit code is 0 when all four checks report `OK` and 1 when any check reports `AVISO`.

The quoted examples in the table are in Portuguese.

| # | Check | Where it looks | When it reports `AVISO` |
|---|---|---|---|
| 1 | Short first paragraph | First paragraph, skipping `#` headings | It exceeds 60 words |
| 2 | No filler opening | First 200 characters of the first paragraph | It finds a phrase such as "neste texto", "vamos falar", "você já se perguntou", or "antes de começar" from the `AQUECIMENTO` list |
| 3 | Number or decision | First two sentences | It finds neither a digit nor a whole word from the `DECISAO` list, such as "deve", "use", "evite", "não", "contrate", or "basta" |
| 4 | No "Conclusão" section | Full text | A Markdown heading starts with "Conclus" |

To change the 60-word limit or the lists, edit the top of `confere.py`.

### Tests

```bash
python3 -m unittest discover -s tests -v
```

The eight cases in `tests/test_confere.py` cover a text that passes all four checks, one warning for each of the four checks, empty text, `exemplos/antes.md` with three warnings, and `exemplos/depois.md` with all checks passing.

### Files

| File | What it is |
|---|---|
| [PROMPT.md](PROMPT.md) (in Portuguese) | The ready-to-use prompt for rewriting text with AI |
| `confere.py` | The script that runs the four checks |
| `tests/test_confere.py` | The eight tests |
| `exemplos/antes.md`, `exemplos/depois.md` | The same text in traditional school essay order and with the answer first |
| [FALHAS.md](FALHAS.md) (in Portuguese) | What broke and how it was fixed |
| [CHAMADA.md](CHAMADA.md) (in Portuguese) | The promotional copy used in the guide, on the portal, and on Telegram |
| `capa/capa.png` | The catalog cover |
| `guia/` | The guide page in Portuguese, English (`en/`), and Spanish (`es/`), hosted on GitHub Pages |

## The process, from start to finish

🧠 You in an AI session · ⚙️ Script · 🤖 `claude -p` (unused in this kit)

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Ask the AI to read and explain the kit. It waits for your approval before making changes. | Paste the prompt from “Get started without coding” | 🧠 |
| 2 | Download the kit and run the tests | `git clone …` and `python3 -m unittest discover -s tests` | ⚙️ |
| 3 | Rewrite the text with the answer first | Paste `PROMPT.md` and the text into the AI chat | 🧠 |
| 4 | Check the opening of the rewritten text | `python3 confere.py texto-novo.md` | ⚙️ |
| 5 | Read only the first paragraph. Would someone who stops there know what to do? | — | 🧠 |
| 6 | Publish. If the title only names the topic, such as “Internet plans,” revise it to give the answer. | — | 🧠 |
| 7 | Publish updates to the guide | `git push` → GitHub Actions publishes `guia/` to GitHub Pages | ⚙️ |

## Sources

- Jakob Nielsen described the F-shaped pattern for reading on screens in 2006. [F-Shaped Pattern For Reading Web Content, Nielsen Norman Group](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content-discovered/)
- Barbara Minto developed the Pyramid Principle while working as a McKinsey consultant. It puts the answer before the reasons. [Barbara Minto](https://www.barbaraminto.com/)
- The kit grew out of a short video in which a guest argued for rewriting online content in this format. The video is outside the repository.

**INEMA.CLUB** · https://inema.club