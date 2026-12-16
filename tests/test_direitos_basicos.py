import json
import os
import sys
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from direitos_basicos import core  # noqa: E402
from direitos_basicos.server import fazer_handler  # noqa: E402
from direitos_basicos.web import PAGINA  # noqa: E402


class TestAnalisar(unittest.TestCase):
    def test_demo_valores_conferidos(self):
        d = core.demo()
        self.assertTrue(d["simulacao_local"])
        self.assertEqual(d["total_cenarios"], 8)
        self.assertEqual(d["dias_desde_evento"], 6)
        arrependimento = d["direitos"][0]
        self.assertEqual(arrependimento["data_limite"], "2026-12-17")
        self.assertEqual(arrependimento["dias_restantes"], 1)
        self.assertEqual(arrependimento["situacao"], "dentro do prazo")
        self.assertEqual(d["prontidao_documentos_pct"], 67)
        self.assertEqual(d["documentos_faltando"],
                         ["protocolo do cancelamento"])
        self.assertEqual(len(d["alertas_clausulas"]), 2)
        self.assertIn("não é aconselhamento jurídico", d["ressalva"])

    def test_demo_deterministica(self):
        self.assertEqual(core.demo(), core.demo())

    def test_prazo_passado(self):
        d = core.analisar({"cenario": "compra-online",
                           "data_evento": "2026-12-01",
                           "data_referencia": "2026-12-16"})
        self.assertEqual(d["direitos"][0]["dias_restantes"], -8)
        self.assertEqual(d["direitos"][0]["situacao"],
                         "prazo típico já passou")

    def test_sem_prazo_fixo(self):
        d = core.analisar({"cenario": "dados-pessoais",
                           "data_evento": "2026-12-16"})
        self.assertIsNone(d["direitos"][0]["data_limite"])
        self.assertEqual(d["prontidao_documentos_pct"], 0)

    def test_cenario_desconhecido(self):
        with self.assertRaises(core.ErroDireitos):
            core.analisar({"cenario": "nada", "data_evento": "2026-12-16"})

    def test_data_invalida_e_referencia_anterior(self):
        with self.assertRaises(core.ErroDireitos):
            core.analisar({"cenario": "compra-online",
                           "data_evento": "16/12/2026"})
        with self.assertRaises(core.ErroDireitos):
            core.analisar({"cenario": "compra-online",
                           "data_evento": "2026-12-16",
                           "data_referencia": "2026-12-01"})

    def test_clausulas_com_e_sem_acento(self):
        achados = core.detectar_clausulas(
            "Multa de 100% e foro da comarca de São Paulo.")
        self.assertEqual(len(achados), 2)
        self.assertEqual(core.detectar_clausulas(""), [])
        self.assertEqual(core.detectar_clausulas("contrato justo"), [])

    def test_grafico_deterministico(self):
        g = core.grafico_svg()
        self.assertEqual(g, core.grafico_svg())
        self.assertIn("7 dias", g)
        self.assertIn("90 dias", g)
        self.assertIn("não é aconselhamento jurídico", g)

    def test_pagina_sem_cdn_e_com_ressalva(self):
        self.assertIn("ARA 146", PAGINA)
        self.assertIn("não é aconselhamento jurídico", PAGINA)
        self.assertNotIn("https://", PAGINA)
        self.assertNotIn("http://", PAGINA.replace("http://127.0.0.1", ""))


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = ThreadingHTTPServer(("127.0.0.1", 0), fazer_handler())
        cls.porta = cls.servidor.server_address[1]
        cls.thread = threading.Thread(target=cls.servidor.serve_forever,
                                      daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, rota):
        with urllib.request.urlopen(
                f"http://127.0.0.1:{self.porta}{rota}") as r:
            return r.status, r.read().decode("utf-8")

    def test_health_demo_cenarios_pagina(self):
        status, corpo = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(corpo),
                         {"ok": True, "agente": "ara146", "porta": 1460})
        _, corpo = self._get("/api/demo")
        self.assertEqual(json.loads(corpo)["dias_desde_evento"], 6)
        _, corpo = self._get("/api/cenarios")
        self.assertEqual(len(json.loads(corpo)), 8)
        _, corpo = self._get("/")
        self.assertIn("Direitos Básicos", corpo)

    def test_post_analisar_e_erro(self):
        pedido = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/analisar",
            data=json.dumps({"cenario": "produto-defeito",
                             "data_evento": "2026-11-20",
                             "data_referencia": "2026-12-16"}).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(pedido) as r:
            d = json.loads(r.read())
        self.assertEqual(d["direitos"][0]["data_limite"], "2027-02-18")
        pedido = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/analisar",
            data=b'{"cenario":"x"}',
            headers={"Content-Type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(pedido)
        self.assertEqual(ctx.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
