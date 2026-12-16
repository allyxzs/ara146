# ARA 146 — Direitos Básicos

![Demonstração do ARA 146](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo: balança neon azul sobre azul-marinho">

**Cidadania, contratos e consumo consciente — seus direitos em linguagem
simples, pesados na balança, sem sair da sua máquina.**

O ARA 146 é um guia educacional local em Python (só biblioteca padrão):
você escolhe um cenário comum (compra online, produto com defeito,
cobrança indevida, cancelamento, dados pessoais…), informa as datas e
ele mostra os direitos aplicáveis, os prazos típicos calculados, os
documentos para guardar, os próximos passos e os canais oficiais. Um
detector de cláusulas passa a lupa em trechos de contrato que merecem
atenção.

> ⚖️ **Ressalva honesta:** conteúdo educacional, **não é aconselhamento
> jurídico**. As regras citadas são as gerais (CDC, LGPD); cada caso
> concreto tem detalhes. Para o seu caso, procure o Procon, a Defensoria
> Pública ou um advogado.

## O que ele faz

- **8 cenários** de consumo, contratos e cidadania, cada um com direitos,
  base legal geral, passos práticos, documentos e canais.
- **Prazos calculados** — arrependimento em 7 dias, garantia legal de
  90 dias, conserto em 30 dias: informe a data do evento e veja a data
  limite típica e quantos dias restam.
- **Checklist de documentos** com percentual de prontidão.
- **Lupa de cláusulas** — aponta sinais como “sem direito a reembolso”,
  “multa de 100%” e renovação automática sem aviso (com ou sem acento).
- **100% local e offline** — sem contas, sem nuvem, sem telemetria.

## Demonstração (valores conferidos)

A demo usa um caso fictício fixo: compra online em 2026-12-10, referência
2026-12-16.

```console
$ ./bin/ara146 demo
```

Resultado: **6 dias desde a compra**, **resta 1 dia** do prazo de
arrependimento (limite típico 2026-12-17), **67% dos documentos** em
mãos (falta o protocolo do cancelamento) e **2 alertas de cláusula**
(“sem direito a reembolso” e renovação automática sem aviso).

![Interface: dashboard azul-marinho com balança neon](assets/print.png)

![Gráfico de prazos típicos](assets/grafico.svg)

## Como rodar

Pré-requisito: Python 3.10+. Sem dependências externas.

```bash
./bin/ara146 demo                        # caso fictício offline
./bin/ara146 cenarios                    # lista os 8 cenários
./bin/ara146 analisar exemplo/caso.json  # prazos/documentos/cláusulas
./bin/ara146 grafico                     # regenera assets/grafico.svg
./bin/ara146 serve                       # http://127.0.0.1:1460
./bin/ara146 --version
```

O arquivo de caso é JSON: `cenario`, `data_evento`, `data_referencia`
(opcional), `documentos_em_maos` e `texto_contrato` (opcional).

## Interface web

`./bin/ara146 serve` sobe o dashboard em **http://127.0.0.1:1460**
(somente localhost): azul-marinho com vidro e neon azul, balança-herói
animada, pílulas de cenários, cartões de direitos com prazo restante e
formulário para analisar o seu caso.

API JSON local:

| Rota | O que devolve |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara146", "porta": 1460}` |
| `GET /api/demo` | a análise completa da demo (simulação local) |
| `GET /api/cenarios` | os 8 cenários educacionais |
| `POST /api/analisar` | corpo do caso em JSON → direitos, prazos, documentos e alertas |

## Testes

```bash
make test    # unittest: prazos, cláusulas, demo, gráfico e servidor
make check   # testes + gráfico byte a byte + demo + exemplo
```

## Privacidade

Local e privado por construção: os dados do caso são lidos do seu disco
ou digitados na página local, a interface escuta só em `127.0.0.1` e
nenhum comando usa rede. Sem contas, sem telemetria, sem nuvem.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
