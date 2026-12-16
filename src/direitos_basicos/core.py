"""Núcleo do ARA 146 — Direitos Básicos (cidadania, contratos e consumo).

Conteúdo educacional em linguagem simples sobre direitos do consumidor
e do cidadão no Brasil (regras gerais do Código de Defesa do Consumidor
e da LGPD). NÃO é aconselhamento jurídico: cada caso tem detalhes que
só um profissional ou órgão oficial pode avaliar.
"""
import re
import unicodedata
from datetime import date, timedelta

VERSAO = "1.0.0"
PORTA = 1460
RESSALVA = ("Conteúdo educacional, não é aconselhamento jurídico. "
            "Para o seu caso concreto, procure o Procon, a Defensoria "
            "Pública ou um advogado.")

# Cada cenário: direitos com prazo típico em dias (None = sem prazo fixo
# simples), passos práticos, documentos para guardar e canais oficiais.
CENARIOS = [
    {
        "id": "compra-online",
        "titulo": "Comprei pela internet e me arrependi",
        "categoria": "consumo",
        "resumo": "Compra fora da loja física (internet, telefone, catálogo) "
                  "tem prazo de arrependimento sem precisar justificar.",
        "direitos": [
            {"titulo": "Arrependimento em 7 dias",
             "descricao": "Desistir da compra feita fora do estabelecimento "
                          "em até 7 dias do recebimento, com devolução do "
                          "valor pago (incluindo frete).",
             "prazo_dias": 7, "base": "CDC, art. 49 (regra geral)"},
            {"titulo": "Informação clara antes da compra",
             "descricao": "Preço total, frete, prazo de entrega e dados do "
                          "vendedor devem estar claros antes de fechar.",
             "prazo_dias": None, "base": "CDC, arts. 6º e 31 (regra geral)"},
        ],
        "passos": ["Registre o pedido de cancelamento por escrito (e-mail "
                   "ou chat) e guarde o protocolo.",
                   "Devolva o produto sem uso, do jeito que chegou.",
                   "Acompanhe o estorno no mesmo meio de pagamento."],
        "documentos": ["confirmação do pedido", "nota fiscal ou recibo",
                       "protocolo do cancelamento"],
        "canais": ["SAC da loja", "Procon", "consumidor.gov.br"],
    },
    {
        "id": "produto-defeito",
        "titulo": "O produto veio com defeito",
        "categoria": "consumo",
        "resumo": "Produto com defeito tem garantia legal mesmo sem garantia "
                  "da loja; o fornecedor tem prazo para consertar.",
        "direitos": [
            {"titulo": "Garantia legal: 90 dias (durável)",
             "descricao": "Para produtos duráveis (geladeira, celular), a "
                          "garantia legal é de 90 dias; para não duráveis "
                          "(alimentos), 30 dias.",
             "prazo_dias": 90, "base": "CDC, art. 26 (regra geral)"},
            {"titulo": "Conserto em até 30 dias",
             "descricao": "Se o defeito não for resolvido em 30 dias, você "
                          "pode escolher troca, devolução do valor ou "
                          "abatimento do preço.",
             "prazo_dias": 30, "base": "CDC, art. 18 (regra geral)"},
        ],
        "passos": ["Avise a loja/assistência por escrito e guarde o protocolo.",
                   "Guarde a ordem de serviço com a data de entrada.",
                   "Se passar de 30 dias sem solução, formalize sua escolha "
                   "(troca, devolução ou abatimento)."],
        "documentos": ["nota fiscal", "ordem de serviço",
                       "protocolo do atendimento"],
        "canais": ["loja ou fabricante", "Procon", "consumidor.gov.br"],
    },
    {
        "id": "cobranca-indevida",
        "titulo": "Cobraram um valor que eu não devia",
        "categoria": "consumo",
        "resumo": "Cobrança indevida deve ser contestada; quem pagou valor "
                  "indevido tem direito à devolução, em regra em dobro.",
        "direitos": [
            {"titulo": "Devolução do valor indevido",
             "descricao": "Valor cobrado indevidamente e já pago deve ser "
                          "devolvido; a regra geral prevê o dobro, salvo "
                          "engano justificável.",
             "prazo_dias": None, "base": "CDC, art. 42 (regra geral)"},
            {"titulo": "Não ser exposto a constrangimento",
             "descricao": "A cobrança não pode usar ameaça, constrangimento "
                          "nem expor você a ridículo.",
             "prazo_dias": None, "base": "CDC, art. 42 (regra geral)"},
        ],
        "passos": ["Conteste por escrito e peça o detalhamento da cobrança.",
                   "Guarde fatura, comprovantes e protocolos.",
                   "Se negativarem seu nome por dívida indevida, registre "
                   "reclamação e guarde as provas."],
        "documentos": ["fatura ou boleto", "comprovante de pagamento",
                       "protocolo da contestação"],
        "canais": ["SAC da empresa", "Procon", "consumidor.gov.br"],
    },
    {
        "id": "preco-anunciado",
        "titulo": "O preço na prateleira era outro",
        "categoria": "consumo",
        "resumo": "A oferta anunciada obriga quem anuncia: preço, condições "
                  "e características divulgados devem ser cumpridos.",
        "direitos": [
            {"titulo": "Oferta vincula o fornecedor",
             "descricao": "Se o anúncio prometeu um preço ou condição, a "
                          "loja deve cumprir ou você pode desistir com "
                          "devolução do que pagou.",
             "prazo_dias": None, "base": "CDC, arts. 30 e 35 (regra geral)"},
        ],
        "passos": ["Fotografe o anúncio/etiqueta com data e preço.",
                   "Peça o cumprimento da oferta no caixa ou SAC.",
                   "Guarde a nota com o valor efetivamente cobrado."],
        "documentos": ["foto do anúncio", "nota fiscal", "protocolo"],
        "canais": ["gerência da loja", "Procon", "consumidor.gov.br"],
    },
    {
        "id": "contrato-assinatura",
        "titulo": "Quero cancelar uma assinatura/contrato",
        "categoria": "contratos",
        "resumo": "Cancelar deve ser tão fácil quanto contratar; multa de "
                  "fidelidade, quando existe, deve ser proporcional.",
        "direitos": [
            {"titulo": "Cancelamento acessível",
             "descricao": "Você pode pedir o cancelamento pelos mesmos "
                          "canais da contratação e deve receber protocolo "
                          "e confirmação.",
             "prazo_dias": None, "base": "CDC e regras da Anatel/ANS, "
                                        "conforme o serviço (regra geral)"},
            {"titulo": "Multa proporcional",
             "descricao": "Multa por quebra de fidelidade deve ser "
                          "proporcional ao tempo que falta, nunca o valor "
                          "cheio do contrato restante como punição.",
             "prazo_dias": None, "base": "CDC, art. 51 (regra geral)"},
        ],
        "passos": ["Peça o cancelamento por escrito e anote o protocolo.",
                   "Confira a fatura seguinte: cobrança após o cancelamento "
                   "é indevida.",
                   "Guarde a confirmação de cancelamento."],
        "documentos": ["contrato", "protocolo do cancelamento",
                       "última fatura"],
        "canais": ["SAC da empresa", "agência reguladora do setor",
                   "Procon"],
    },
    {
        "id": "dados-pessoais",
        "titulo": "Quero saber o que fazem com meus dados",
        "categoria": "cidadania",
        "resumo": "A LGPD dá a você direitos sobre seus dados pessoais: "
                  "saber, corrigir e, em muitos casos, apagar.",
        "direitos": [
            {"titulo": "Acesso e correção",
             "descricao": "Você pode pedir confirmação de quais dados a "
                          "empresa guarda e corrigir dados incompletos ou "
                          "errados.",
             "prazo_dias": None, "base": "LGPD, art. 18 (regra geral)"},
            {"titulo": "Eliminação quando cabível",
             "descricao": "Dados tratados só com seu consentimento podem "
                          "ser eliminados a pedido, salvo obrigação legal "
                          "de guardar.",
             "prazo_dias": None, "base": "LGPD, art. 18 (regra geral)"},
        ],
        "passos": ["Faça o pedido ao canal de privacidade da empresa.",
                   "Guarde a resposta e o protocolo.",
                   "Sem resposta, é possível reclamar à ANPD."],
        "documentos": ["pedido enviado", "resposta da empresa", "protocolo"],
        "canais": ["encarregado de dados da empresa", "ANPD"],
    },
    {
        "id": "atendimento-publico",
        "titulo": "Preciso resolver algo num órgão público",
        "categoria": "cidadania",
        "resumo": "Atendimento público deve ter protocolo, prazo informado "
                  "e canal de ouvidoria para reclamar.",
        "direitos": [
            {"titulo": "Protocolo e acompanhamento",
             "descricao": "Todo pedido deve gerar número de protocolo para "
                          "acompanhar o andamento.",
             "prazo_dias": None, "base": "Lei 13.460/2017 (regra geral)"},
            {"titulo": "Ouvidoria",
             "descricao": "Se o atendimento falhar, a ouvidoria do órgão "
                          "recebe a reclamação e deve responder.",
             "prazo_dias": None, "base": "Lei 13.460/2017 (regra geral)"},
        ],
        "passos": ["Leve documento de identidade e os papéis do caso.",
                   "Anote protocolo, nome do atendente e prazo prometido.",
                   "Sem solução no prazo, registre na ouvidoria."],
        "documentos": ["documento de identidade", "número do protocolo",
                       "comprovantes do caso"],
        "canais": ["órgão responsável", "ouvidoria do órgão",
                   "Defensoria Pública"],
    },
    {
        "id": "documento-perdido",
        "titulo": "Perdi meus documentos",
        "categoria": "cidadania",
        "resumo": "Registre a perda e emita segunda via; em muitos casos a "
                  "segunda via para pessoas em situação de vulnerabilidade "
                  "é gratuita.",
        "direitos": [
            {"titulo": "Registrar a perda",
             "descricao": "O boletim de ocorrência (online em muitos "
                          "estados) protege você de uso indevido dos "
                          "documentos.",
             "prazo_dias": None, "base": "procedimento estadual (regra geral)"},
            {"titulo": "Segunda via",
             "descricao": "RG, CPF e título têm canais próprios de segunda "
                          "via; confira gratuidade no seu estado.",
             "prazo_dias": None, "base": "órgãos emissores (regra geral)"},
        ],
        "passos": ["Registre o boletim de ocorrência da perda.",
                   "Avise banco e operadora se perdeu cartões/chip.",
                   "Peça as segundas vias nos órgãos emissores."],
        "documentos": ["boletim de ocorrência", "foto 3x4 (se pedida)",
                       "comprovante de residência"],
        "canais": ["delegacia online do estado", "Poupatempo ou equivalente",
                   "Receita Federal (CPF)"],
    },
]

# Sinais de cláusula que merece leitura com lupa (educacional).
CLAUSULAS = [
    (r"sem direito a (reembolso|devolucao|cancelamento)",
     "“Sem direito a reembolso/cancelamento”",
     "Direitos previstos em lei (como o arrependimento em 7 dias) não "
     "podem ser afastados por cláusula."),
    (r"multa de 100\s*%",
     "Multa de 100%",
     "Multa deve ser proporcional; 100% do valor costuma ser sinal de "
     "cláusula abusiva."),
    (r"renovacao automatica sem aviso",
     "Renovação automática sem aviso",
     "Renovar sem avisar e sem chance de cancelar é sinal de alerta."),
    (r"isent[ao] de qualquer responsabilidade",
     "Isenção total de responsabilidade",
     "Nenhuma cláusula apaga a responsabilidade prevista em lei."),
    (r"alterar (este contrato|as condicoes|os precos) sem aviso",
     "Alteração unilateral sem aviso",
     "Mudar preço/condição sem avisar você é sinal de alerta."),
    (r"autorizo o compartilhamento dos meus dados com terceiros",
     "Compartilhamento amplo de dados",
     "Confira com quem seus dados serão compartilhados e para quê (LGPD)."),
    (r"foro da comarca de",
     "Foro distante da sua cidade",
     "Cláusula que obriga você a processar longe de casa merece atenção."),
]


class ErroDireitos(ValueError):
    pass


def _sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFKD", texto.lower())
                   if not unicodedata.combining(c))


def detectar_clausulas(texto):
    """Aponta trechos de contrato que merecem leitura com lupa."""
    if not texto:
        return []
    normalizado = _sem_acento(texto)
    achados = []
    for padrao, titulo, explicacao in CLAUSULAS:
        m = re.search(padrao, normalizado)
        if m:
            achados.append({"sinal": titulo, "explicacao": explicacao,
                            "trecho": texto[m.start():m.end()]})
    return achados


def _data(valor, campo):
    try:
        return date.fromisoformat(str(valor))
    except (TypeError, ValueError):
        raise ErroDireitos(f"data inválida em {campo}: {valor!r} "
                           "(use AAAA-MM-DD)")


def cenario_por_id(cenario_id):
    for c in CENARIOS:
        if c["id"] == cenario_id:
            return c
    ids = ", ".join(c["id"] for c in CENARIOS)
    raise ErroDireitos(f"cenário desconhecido: {cenario_id!r}. Opções: {ids}")


def analisar(entrada):
    """Analisa um caso: prazos, documentos em mãos e cláusulas de alerta.

    entrada: {"cenario": id, "data_evento": "AAAA-MM-DD",
              "data_referencia": "AAAA-MM-DD" (opcional; padrão = evento),
              "documentos_em_maos": [..], "texto_contrato": ".." (opcional)}
    """
    if not isinstance(entrada, dict):
        raise ErroDireitos("a entrada precisa ser um objeto JSON")
    cenario = cenario_por_id(entrada.get("cenario", ""))
    evento = _data(entrada.get("data_evento"), "data_evento")
    referencia = _data(entrada.get("data_referencia", evento.isoformat()),
                       "data_referencia")
    if referencia < evento:
        raise ErroDireitos("data_referencia anterior à data_evento")

    direitos = []
    for d in cenario["direitos"]:
        item = dict(d)
        if d["prazo_dias"] is None:
            item.update({"data_limite": None, "dias_restantes": None,
                         "situacao": "sem prazo fixo simples"})
        else:
            limite = evento + timedelta(days=d["prazo_dias"])
            restantes = (limite - referencia).days
            item.update({
                "data_limite": limite.isoformat(),
                "dias_restantes": restantes,
                "situacao": ("dentro do prazo" if restantes >= 0
                             else "prazo típico já passou"),
            })
        direitos.append(item)

    em_maos = [str(x) for x in entrada.get("documentos_em_maos", [])]
    faltando = [d for d in cenario["documentos"] if d not in em_maos]
    prontidao = round(100 * (len(cenario["documentos"]) - len(faltando))
                      / len(cenario["documentos"]))
    alertas = detectar_clausulas(entrada.get("texto_contrato", ""))

    return {
        "agente": "ara146",
        "cenario": cenario["id"],
        "titulo": cenario["titulo"],
        "categoria": cenario["categoria"],
        "resumo": cenario["resumo"],
        "data_evento": evento.isoformat(),
        "data_referencia": referencia.isoformat(),
        "dias_desde_evento": (referencia - evento).days,
        "direitos": direitos,
        "passos": cenario["passos"],
        "documentos_necessarios": cenario["documentos"],
        "documentos_faltando": faltando,
        "prontidao_documentos_pct": prontidao,
        "alertas_clausulas": alertas,
        "canais": cenario["canais"],
        "ressalva": RESSALVA,
    }


def listar_cenarios():
    return [{"id": c["id"], "titulo": c["titulo"], "categoria": c["categoria"],
             "resumo": c["resumo"]} for c in CENARIOS]


# Demo determinística offline: compra online em 2026-12-10, referência
# fixa 2026-12-16 (6 dias depois — resta 1 dia do arrependimento).
DEMO_ENTRADA = {
    "cenario": "compra-online",
    "data_evento": "2026-12-10",
    "data_referencia": "2026-12-16",
    "documentos_em_maos": ["confirmação do pedido", "nota fiscal ou recibo"],
    "texto_contrato": "O cliente declara que a compra é sem direito a "
                      "reembolso e aceita renovação automática sem aviso.",
}


def demo():
    resultado = analisar(DEMO_ENTRADA)
    resultado["simulacao_local"] = True
    resultado["total_cenarios"] = len(CENARIOS)
    return resultado


def grafico_svg():
    """Prazos típicos (dias) dos direitos com prazo fixo, por cenário."""
    linhas = []
    for c in CENARIOS:
        for d in c["direitos"]:
            if d["prazo_dias"] is not None:
                linhas.append((f"{c['id']}: {d['titulo']}", d["prazo_dias"]))
    linhas.sort(key=lambda x: x[1])
    altura = 130 + 44 * len(linhas)
    partes = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="760" '
        f'height="{altura}" viewBox="0 0 760 {altura}" '
        f'font-family="Verdana, sans-serif">',
        f'<rect width="760" height="{altura}" fill="#050d1f"/>',
        '<text x="40" y="46" font-size="23" fill="#eaf2ff">ARA 146 — '
        'Direitos Básicos</text>',
        '<text x="40" y="72" font-size="14" fill="#8fb3e8">prazos típicos '
        'em dias (regras gerais, conteúdo educacional)</text>',
    ]
    y = 104
    for rotulo, dias in linhas:
        largura = round(420 * dias / 90)
        partes.append(
            f'<text x="40" y="{y + 16}" font-size="13" fill="#cfe1ff">'
            f'{rotulo}</text>')
        partes.append(
            f'<rect x="40" y="{y + 22}" width="{largura}" height="14" '
            f'rx="7" fill="#38bdf8"/>'
            f'<text x="{52 + largura}" y="{y + 34}" font-size="14" '
            f'fill="#7dd3fc">{dias} dias</text>')
        y += 44
    partes.append(
        f'<text x="40" y="{altura - 16}" font-size="12" fill="#5b7bab">'
        'educacional, não é aconselhamento jurídico · 127.0.0.1:1460</text>')
    partes.append("</svg>")
    return "\n".join(partes) + "\n"
