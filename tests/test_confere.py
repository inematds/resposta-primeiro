"""Testes do confere.py: cada uma das 4 checagens, os exemplos do kit e a leitura pela entrada padrão.

Rodar: python3 -m unittest discover -s tests -v
"""
import subprocess
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONFERE = RAIZ / "confere.py"


def roda(texto=None, arquivo=None):
    args = [sys.executable, str(CONFERE), str(arquivo) if arquivo else "-"]
    r = subprocess.run(args, input=texto, capture_output=True, text=True, timeout=30)
    return r.returncode, r.stdout


BOM = "# Plano\n\nContrate fibra de 300 Mbps: basta para 3 pessoas.\n\n## Por quê\n\nA fibra oscila menos.\n"


class Checagens(unittest.TestCase):
    def test_texto_bom_passa_nas_4(self):
        cod, out = roda(BOM)
        self.assertEqual(cod, 0, out)
        self.assertEqual(out.count("OK    "), 4)

    def test_1_primeiro_paragrafo_longo(self):
        longo = "Contrate fibra. " + " ".join(["palavra"] * 70)
        cod, out = roda(longo)
        self.assertEqual(cod, 1)
        self.assertIn("AVISO primeiro parágrafo com", out)

    def test_2_aquecimento(self):
        cod, out = roda("Neste texto vamos falar de internet e você deve contratar fibra.\n")
        self.assertEqual(cod, 1)
        self.assertIn("AVISO abertura sem aquecimento", out)

    def test_3_sem_numero_nem_decisao(self):
        cod, out = roda("A internet faz parte da vida. Todo mundo usa todo dia.\n")
        self.assertEqual(cod, 1)
        self.assertIn("AVISO número ou palavra de decisão", out)

    def test_4_conclusao_no_fim(self):
        cod, out = roda(BOM + "\n## Conclusão\n\nEm resumo, fibra.\n")
        self.assertEqual(cod, 1)
        self.assertIn("AVISO sem seção \"Conclusão\"", out)

    def test_texto_vazio(self):
        cod, out = roda("# Só título\n")
        self.assertEqual(cod, 1)
        self.assertIn("texto vazio", out)


class Exemplos(unittest.TestCase):
    def test_antes_da_3_avisos(self):
        cod, out = roda(arquivo=RAIZ / "exemplos" / "antes.md")
        self.assertEqual(cod, 1)
        self.assertEqual(out.count("AVISO"), 3, out)

    def test_depois_passa(self):
        cod, out = roda(arquivo=RAIZ / "exemplos" / "depois.md")
        self.assertEqual(cod, 0, out)


if __name__ == "__main__":
    unittest.main()
