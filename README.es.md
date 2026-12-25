# Respuesta primero

[![Respuesta primero: la conclusión en la primera frase de tu texto](guia/assets/banner-es.jpg)](https://inematds.github.io/resposta-primeiro/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

**Tu lector lee el comienzo. Empieza por la respuesta.** En internet, la gente presta más atención al comienzo del texto. Si dejas la conclusión para el final, quienes dejan de leer antes se la pierden.

Respuesta primero es un kit gratuito para quienes escriben publicaciones, correos, informes o presentaciones. Incluye una instrucción lista para pedirle a tu IA que reescriba el texto con la conclusión en la primera frase. También trae un programa que comprueba en tu computadora si el comienzo contiene la respuesta. La instrucción funciona en cualquier chat de IA. El programa solo necesita Python 3 y funciona sin internet ni servicios de pago.

## 📖 Guía de uso

Guía completa sin detalles técnicos en **https://inematds.github.io/resposta-primeiro/guia/es/**

## Para empezar sin programar

Abre Claude Code o Codex en una carpeta tuya y pega este texto.

```text
Lee el repositorio https://github.com/inematds/resposta-primeiro (el README, PROMPT.md y confere.py). Explícame en palabras sencillas qué significa escribir con la respuesta primero y qué comprueba el programa. No instales ni cambies nada sin mi permiso. Cuando te dé permiso, descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que pasaron. Luego, cada vez que pegue un texto, reescríbelo siguiendo las reglas de PROMPT.md y sin inventar datos. Ejecuta confere.py sobre el texto nuevo y muéstrame lado a lado el primer párrafo original y el nuevo. Explica cada AVISO y qué cambió. El programa de comprobación solo funciona con textos en portugués. Para otro idioma, usa solo las reglas de PROMPT.md y revisa el primer párrafo a mano.
```

¿Solo quieres la instrucción para reescribir el texto, sin instalar nada? Pégala en tu chat de IA junto con el texto. [PROMPT.md](PROMPT.md) (en portugués).

## Qué no hace

- El programa solo revisa la forma del comienzo. Cita una fuente para cada cifra o dato.
- El kit no garantiza que una IA cite tu texto ni que aparezca más arriba en Google.
- El programa reconoce palabras en portugués. Para un texto en inglés o español, usa solo la instrucción.
- La lista de frases introductorias vacías es corta. Revisa tú el primer párrafo.
- En un cuento, una crónica o una noticia compleja, puede convenir dejar la conclusión para más adelante.

## Cuánto cuesta

La guía y el kit son gratuitos. Solo necesitas tener un chat de IA, y cada texto reescrito gasta el límite de tu plan en ella. El verificador funciona en tu equipo, sin cobro por uso. Precio de la IA: consulta el precio en el sitio oficial.

- **🧠 IA:** Lee tu texto y lo reescribe con la conclusión en la primera frase. En Claude Code o en Codex, también explica el kit y lo instala si le dices que sí. Gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** El verificador hace 4 comprobaciones sobre cómo empieza el texto, y las pruebas muestran si funciona. Solo pide Python 3, funciona sin internet y no gasta IA.

## Qué incluye el kit

Este kit te ayuda a empezar tus textos con la conclusión, para que quien lea solo el principio ya sepa qué hacer. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Instrucción lista para reescribir (en portugués)](PROMPT.md)**: le indica a tu IA que reescriba el texto con la conclusión en la primera frase, sin inventar datos, y que diga qué cambió.
- **[Verificador de cómo empieza el texto](confere.py)**: hace 4 comprobaciones de forma sobre textos en portugués y muestra OK o AVISO en cada una, sin internet.

**Qué más incluye**

- **[Ejemplo de antes y después](exemplos/)**: muestra el mismo texto sobre planes de internet con la estructura escolar y con la respuesta primero.
- **[Pruebas del verificador](tests/test_confere.py)**: comprueban, en 8 casos, si el programa da OK y AVISO cuando corresponde, incluso en los dos textos de ejemplo.

---

## Instalación técnica

### Requisitos previos

- Python 3. Solo se usa la biblioteca estándar.
- Probado en Linux con Python 3.12 el 09/12/2026.

### Descargar

```bash
git clone https://github.com/inematds/resposta-primeiro.git
cd resposta-primeiro
```

### Comprobar un texto

```bash
python3 confere.py texto.md
cat texto.md | python3 confere.py -
```

El programa responde en portugués, como se ve en esta salida real del ejemplo del kit que deja la conclusión para el final.

```text
OK    primeiro parágrafo com 26 palavras (limite 60)
AVISO abertura sem aquecimento: achei ['neste texto', 'vamos falar']
AVISO número ou palavra de decisão nas 2 primeiras frases
AVISO sem seção "Conclusão" no fim (a conclusão já abriu o texto)
```

El código de salida es `0` cuando las cuatro comprobaciones dan `OK` y `1` cuando aparece algún `AVISO`.

| # | Comprobación | Qué revisa | Cuándo da `AVISO` |
|---|---|---|---|
| 1 | Primer párrafo corto | El primer párrafo. Omite los encabezados con `#`. | Supera las 60 palabras. |
| 2 | Sin frases introductorias vacías | Los primeros 200 caracteres del primer párrafo. | Aparece una frase en portugués como "neste texto", "vamos falar", "você já se perguntou" o "antes de começar" (lista `AQUECIMENTO`). |
| 3 | Número o decisión | Las dos primeras frases. | No hay ningún dígito ni ninguna palabra completa de la lista `DECISAO`. Ejemplos en portugués: "deve", "use", "evite", "não", "contrate" y "basta". |
| 4 | Sin "Conclusão" | Todo el texto. | Hay un encabezado Markdown que comienza con "Conclus", como "Conclusão" en portugués. |

Para cambiar el límite de 60 palabras o las listas, edita el comienzo de `confere.py`.

### Pruebas

```bash
python3 -m unittest discover -s tests -v
```

`tests/test_confere.py` contiene ocho casos. Comprueba un texto con cuatro `OK`, un `AVISO` por cada una de las cuatro comprobaciones, un texto vacío, `exemplos/antes.md` con tres avisos y `exemplos/depois.md` con todo en `OK`.

### Archivos

| Archivo | Qué es |
|---|---|
| [PROMPT.md](PROMPT.md) (en portugués) | La instrucción lista para pedirle a la IA que reescriba el texto. |
| `confere.py` | El programa que hace las cuatro comprobaciones. |
| `tests/test_confere.py` | Las ocho pruebas. |
| `exemplos/antes.md`, `exemplos/depois.md` | El mismo texto con la conclusión al final y con la respuesta al principio. |
| [FALHAS.md](FALHAS.md) (en portugués) | Los fallos que hubo y cómo se corrigieron. |
| [CHAMADA.md](CHAMADA.md) (en portugués) | El texto de presentación de la guía, el portal y Telegram. |
| `capa/capa.png` | La portada del catálogo. |
| `guia/` | La guía en portugués, inglés (`en/`) y español (`es/`), publicada en GitHub Pages. |

## El proceso, de principio a fin

🧠 Tú en una sesión con la IA · ⚙️ Script · 🤖 `claude -p` (no se usa en este kit).

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Pide a la IA que lea el kit y te lo explique. Los cambios requieren tu permiso. | Pega el texto de «Para empezar sin programar». | 🧠 |
| 2 | Descarga el kit y ejecuta las pruebas. | `git clone …` y `python3 -m unittest discover -s tests` | ⚙️ |
| 3 | Reescribe el texto con la respuesta primero. | Pega el contenido de `PROMPT.md` y tu texto en el chat de IA. | 🧠 |
| 4 | Comprueba el comienzo del texto nuevo si está en portugués. | `python3 confere.py texto-novo.md` | ⚙️ |
| 5 | Lee solo el primer párrafo. ¿Quien deja de leer aquí ya sabe qué hacer? | — | 🧠 |
| 6 | Publica el texto. Si el título solo anuncia el tema, como «Planes de internet», cámbialo para que dé la respuesta. | — | 🧠 |
| 7 | Publica los cambios de la guía cuando la actualices. | `git push` → GitHub Pages (Actions) publica `guia/`. | ⚙️ |

## Fuentes

- Patrón de lectura en «F» en pantalla. Jakob Nielsen, Nielsen Norman Group, 2006. [F-Shaped Pattern For Reading Web Content](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content-discovered/).
- La respuesta antes de las razones. Barbara Minto creó el Principio de la Pirámide cuando trabajaba como consultora en McKinsey. [Barbara Minto](https://www.barbaraminto.com/).
- La idea del kit surgió de un video corto en el que un invitado propone reescribir el contenido de internet con este formato. El video no está en el repositorio.

**INEMA.CLUB** · https://inema.club