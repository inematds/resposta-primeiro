# Falhas

| data | o que quebrou | menor correção | causa |
|---|---|---|---|
| 2026-12-09 | Checagem 3 do `confere.py` passava em quase toda frase: buscava "é ", "são ", "usa" e "porque" como trecho solto, e até o exemplo "antes" dava OK | palavra inteira (`\b`) e lista só com palavras de decisão; teste `test_3_sem_numero_nem_decisao` | prompt |
| 2026-12-09 | Guia v1 feito à mão pelo v3, só em PT e fora do padrão v2 | refeito pela skill `projetos-landing-guia` a partir do modelo `confere-link`; v3 passou a receber o bloco do padrão global (openpcbotv3 3.51.30) | prompt |
