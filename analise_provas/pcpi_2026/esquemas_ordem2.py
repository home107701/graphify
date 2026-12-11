# -*- coding: utf-8 -*-
"""
MÓDULO C — ESQUEMAS VISUAIS (PNG) — Odontologia Legal / Medicina Legal, FGV/PCPI 2026.
Pasta de Ordem II — Perito Oficial Criminal Odontolegista (Edital 02/2025).

Reaproveita o motor de layout em polegadas do módulo da UNICAMP (Sheet/card/arrow),
que evita estouro de texto: canvas virtualmente alto, recorte final pelo conteúdo.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from esquemas_prompt02 import (Sheet, card, arrow, W, M, CW, CW3, HALF, X1, X2, X3, XH2,
                               INK, MUTED, ACC, LIGHT, GREEN, RED, CREAM, GREY)

BLUE = "#eaeef7"
FONTE = ("Fonte: [PV] prova FGV/PCPI 2026 (Q41-Q80); [GB] gabarito definitivo de 25/01/2026; "
         "[AT] análise temática da Pasta de Ordem II. Material de estudo — requer revisão humana especializada.")


def fim(s, name):
    """Fecha a folha com rodapé de fonte próprio (o finish() original tem fonte fixa)."""
    bottom = s.y - 0.10
    s.ax.text(M * 0.6, bottom + 0.16, FONTE, fontsize=6.6, color="#777", va="center")
    bottom -= 0.06
    s.ax.set_ylim(bottom, 40.0)
    s.fig.set_size_inches(W, 40.0 - bottom)
    s.fig.savefig(os.path.join(HERE, name), facecolor="white")
    plt.close(s.fig)
    print("  ok:", name, f"{W:.1f} x {40.0 - bottom:.1f} in")


# =====================================================================================
# 1 — LINHA DO TEMPO DO ATO PERICIAL ODONTOLÓGICO
# =====================================================================================
def esquema_1():
    s = Sheet("ESQUEMA 1 — O ato pericial odontológico: da requisição ao laudo",
              "Linha do tempo com pontos de decisão. Eixo A4 (perícia e limites), com A3 (documento) e "
              "A1 (atribuições). Só a Q46 cobrou o foro; a Q50 e a Q57 cobraram o método.")
    ax = s.ax

    etapas = [
        ("1. REQUISIÇÃO", ["juiz, delegado, conselho", "ou parte (assistente)"]),
        ("2. ACEITE E IMPEDIMENTO", ["verificar suspeição", "e competência técnica"]),
        ("3. EXAME", ["direto: pessoa, peça", "ou documentação"]),
        ("4. DOCUMENTAÇÃO", ["fotos com escala", "antes de manipular"]),
        ("5. LAUDO", ["descrição + quesitos", "+ conclusão fundamentada"]),
    ]
    n = len(etapas)
    gap = 0.22
    cw = (CW - gap * (n - 1)) / n
    top = s.y
    for i, (tit, lines) in enumerate(etapas):
        x = M + i * (cw + gap)
        card(ax, x, top, cw, tit, lines, fs=7.4, tfs=7.6, fc=LIGHT)
        if i:
            arrow(ax, (x - gap + 0.02, top - 0.62), (x - 0.02, top - 0.62), lw=1.0)
    s.y = top - 1.34

    s.row([
        (XH2, HALF, "O QUE O PERITO PODE CONCLUIR",
         ["• existência e extensão da lesão",
          "• compatibilidade entre dano e procedimento",
          "• nexo causal técnico, quando os elementos permitem",
          "• incapacidade, tempo de cura e sequela",
          "• adequação ao padrão técnico aceitável"], {"fc": GREEN}),
        (M, HALF, "O QUE NÃO LHE CABE",
         ["• defender réu ou acusação (Q51-IV, Q57-V)",
          "• opinar sobre valor de indenização (Q54-IV)",
          "• substituir o julgamento do conselho ou do juiz (Q53-IV)",
          "• julgar sem fundamentação (Q50-III, Q51-III)",
          "• dispensar o exame direto da pessoa (Q54-III)"], {"fc": RED}),
    ], gap_after=0.34)

    s.single(M, CW, "REGRA DE OURO DO BLOCO (Q50, Q51, Q54, Q57, Q61, Q62)",
             ["O perito responde O QUE aconteceu e COMO, em linguagem compreensível ao destinatário do laudo "
              "(Q50-II é distrator justamente por exigir tecnicismo hermético).",
              "Culpa profissional — imperícia, negligência, imprudência — é matéria pericial (Q51-II, Q61-II); "
              "valor da indenização e tipificação penal não são.",
              "Imparcialidade não se confunde com ausência da vítima: o exame da pessoa é o próprio objeto "
              "(Q62-I é distrator)."], fc=CREAM, fs=7.6)
    fim(s, "ordem2_esquema_1_ato_pericial.png")


# =====================================================================================
# 2 — HIERARQUIA DOS MÉTODOS DE IDENTIFICAÇÃO
# =====================================================================================
def esquema_2():
    s = Sheet("ESQUEMA 2 — Identificação humana: hierarquia dos métodos e o lugar da odontologia",
              "Árvore hierárquica com exemplos do caderno. Eixo B4 (principal), com B6, B9, B11 e B12. "
              "Treze das 40 questões giram em torno deste esquema (Q55, Q58-Q60, Q63-Q67, Q71, Q76).")
    ax = s.ax

    centre = M + CW / 2 - 2.6
    _, base = s.single(centre, 5.2, "IDENTIFICAÇÃO HUMANA",
                       ["Corpo, ossada ou fragmento sem reconhecimento possível"],
                       gap_after=0.52, fc=LIGHT)
    s.row([
        (X1, CW3, "MÉTODOS PRIMÁRIOS", ["Individualizam. Sustentam", "identificação POSITIVA."], {"fc": GREEN}),
        (X2, CW3, "MÉTODOS SECUNDÁRIOS", ["Apoiam e restringem.", "Não individualizam."], {"fc": CREAM}),
        (X3, CW3, "MÉTODOS AUXILIARES", ["Orientam a busca.", "Não concluem nada."], {"fc": GREY}),
    ], gap_after=0.46)

    arrow(ax, (M + CW * 0.30, base - 0.02), (X1 + CW3 / 2, s.y + 1.02), rad=0.10, lw=1.0)
    arrow(ax, (M + CW * 0.50, base - 0.02), (X2 + CW3 / 2, s.y + 1.02), rad=0.0, lw=1.0)
    arrow(ax, (M + CW * 0.70, base - 0.02), (X3 + CW3 / 2, s.y + 1.02), rad=-0.10, lw=1.0)

    s.row([
        (X1, CW3, "PRIMÁRIOS — EXEMPLOS",
         ["• papiloscopia (Q73, 74, 77)",
          "• odontologia legal (Q55, 63)",
          "• DNA / tecido pulpar (Q64)",
          "• características ósseas"], {"fs": 7.4}),
        (X2, CW3, "SECUNDÁRIOS — EXEMPLOS",
         ["• reconhecimento por familiares (Q63, 67)",
          "• roupas e objetos (Q63)",
          "• estatura e peso estimados (Q64)",
          "• fotos antigas (Q64)"], {"fs": 7.4}),
        (X3, CW3, "AUXILIARES — EXEMPLOS",
         ["• reconstrução facial forense",
          "  (Q58, 59, 60)",
          "• retrato falado e divulgação",
          "  de imagem para reconhecimento"], {"fs": 7.4}),
    ], gap_after=0.34)

    s.row([
        (M, HALF, "POR QUE A ODONTOLOGIA É PRIMÁRIA (Q55, Q66)",
         ["• individualidade: cada arcada é única",
          "• imutabilidade relativa: resiste à carbonização,",
          "  à putrefação e à imersão",
          "• registros ante mortem existem em fichas,",
          "  radiografias e próteses identificáveis",
          "Contraexemplo do caderno: Q66-III e IV trazem princípios",
          "inventados (universalidade, mutabilidade rápida)."], {"fc": GREEN}),
        (XH2, HALF, "RECONSTRUÇÃO FACIAL: O QUE ELA É (Q58-Q60)",
         ["• método INDIRETO, auxiliar e indicativo",
          "• conduz a identificação PRESUNTIVA",
          "• nunca substitui DNA nem comparação odontológica",
          "• depende de espessura de tecidos moles por sexo,",
          "  idade e ancestralidade (Q59)",
          "• software 3D não dispensa conhecimento anatômico"], {"fc": CREAM}),
    ], gap_after=0.34)

    s.single(M, CW, "ARMADILHA CENTRAL DA PROVA",
             ["Confundir COMPATÍVEL com IDENTIFICADO, e método AUXILIAR com método PRIMÁRIO "
              "(Q58-A, Q60-A, Q63-A).",
              "Em desastre de massa (Q63): a equipe multidisciplinar escolhe o método pelo estado do corpo — "
              "carbonizado total vai para odontologia e DNA, não para digitais sem cristas."], fc=RED, fs=7.6)
    fim(s, "ordem2_esquema_2_identificacao.png")


# =====================================================================================
# 3 — QUADRO: FOROS, DOCUMENTOS E PRAZOS DE GUARDA
# =====================================================================================
def esquema_3():
    s = Sheet("ESQUEMA 3 — Documentos odontolegais e os quatro foros de perícia",
              "Quadro comparativo. Eixos A3 (documento) e A4 (foro), com A2 (sigilo). A3 é o eixo mais "
              "frequente do caderno: 13 de 40 questões no consolidado.")
    ax = s.ax

    cols = [
        ("LAUDO", ["Exame de corpo de delito;", "descrição + quesitos +", "conclusão técnica."]),
        ("PARECER", ["Opinião técnico-científica", "sobre matéria específica,", "sem exame de corpo de delito."]),
        ("ATESTADO", ["Afirma estado de saúde ou", "afastamento, na área de", "atuação (Q44)."]),
        ("PRONTUÁRIO", ["Registro do atendimento;", "guarda do profissional;", "acesso pelo paciente (Q45)."]),
    ]
    gap = 0.24
    cw = (CW - gap * 3) / 4
    top = s.y
    for i, (tit, lines) in enumerate(cols):
        card(ax, M + i * (cw + gap), top, cw, tit, lines, fs=7.4, tfs=8.0, fc=BLUE)
    s.y = top - 1.22
    table_top = s.y - 0.24

    foros = [
        ("CÍVEL", "Q50, Q54, Q61", "Dano estético e funcional, nexo e extensão da lesão; laudo descreve, não valora indenização."),
        ("PENAL", "Q51, Q55, Q62", "Materialidade e autoria técnica; laudo odontológico é prova como qualquer outra (Q55-III é distrator)."),
        ("TRABALHISTA", "Q52 (anulada), Q56", "Nexo ocupacional, incapacidade e insalubridade; base normativa NR-15 (Q56-II)."),
        ("ADMINISTRATIVO", "Q53 (anulada), Q57", "Erro técnico e infração ética; parecer subsidia o conselho, não o substitui (Q53-IV)."),
    ]
    lab_w, q_w = 1.75, 2.55
    d_w = CW - lab_w - q_w
    hh, rh = 0.40, 0.55
    y = table_top
    ax.add_patch(Rectangle((M, y - hh), CW, hh, facecolor=INK, edgecolor=INK, zorder=3))
    for xx, txt, ww in ((M, "FORO", lab_w), (M + lab_w, "QUESTÕES", q_w), (M + lab_w + q_w, "O QUE SE PRODUZ", d_w)):
        ax.text(xx + ww / 2, y - hh / 2, txt, ha="center", va="center", fontsize=7.8, fontweight="bold",
                color="white", zorder=4)
    y -= hh
    for i, (f, q, d) in enumerate(foros):
        bg = "#faf8f4" if i % 2 == 0 else "white"
        ax.add_patch(Rectangle((M, y - rh), CW, rh, facecolor=bg, edgecolor="#cfc9bf", linewidth=0.6, zorder=2))
        ax.text(M + lab_w / 2, y - rh / 2, f, ha="center", va="center", fontsize=7.8, fontweight="bold", color=ACC, zorder=4)
        ax.text(M + lab_w + q_w / 2, y - rh / 2, q, ha="center", va="center", fontsize=7.4, color=INK, zorder=4)
        ax.text(M + lab_w + q_w + 0.13, y - rh / 2, d, ha="left", va="center", fontsize=7.4, color=INK, zorder=4)
        y -= rh
    outer_bottom = y
    for xx in (M, M + lab_w, M + lab_w + q_w, M + CW):
        ax.plot([xx, xx], [outer_bottom, table_top], color="#cfc9bf", lw=0.8, zorder=3)
    s.y = outer_bottom - 0.52

    s.row([
        (M, HALF, "SIGILO E ACESSO AO PRONTUÁRIO (Q45, Q57, Q79)",
         ["✗ negar cópia ao próprio paciente alegando sigilo (Q45-II)",
          "✗ ajustar informações para proteger a imagem (Q45-IV)",
          "✗ entregar só as radiografias (Q45-V)",
          "✗ divulgar conteúdo de processo ou dados clínicos (Q57-V, Q79)",
          "✓ cópia integral ao paciente, mediante pedido formal (Q45-I)",
          "✓ laudo sigiloso e técnico (Q57-II)"], {"fc": CREAM}),
        (XH2, HALF, "ATESTADO: O QUE É EXIGÍVEL (Q49)",
         ["✓ identificação do paciente",
          "✓ finalidade do atestado",
          "✓ tempo de repouso indicado em horas",
          "✓ local e data",
          "✓ assinatura manuscrita ou digital",
          "Ponto de atenção: CID não é requisito legal (Q44-C é distrator)."], {"fc": GREEN}),
    ], gap_after=0.28)
    fim(s, "ordem2_esquema_3_documentos_foros.png")


# =====================================================================================
# 4 — FLUXO: VESTÍGIO DE MORDIDA E CADEIA DE CUSTÓDIA
# =====================================================================================
def esquema_4():
    s = Sheet("ESQUEMA 4 — Marca de mordida: fluxo do vestígio e cadeia de custódia",
              "Fluxograma decisório. Eixo B7 (principal), com B12 (material biológico) e A3 (documento). "
              "Sete questões do caderno (Q68-Q72, Q67-IV, Q69).")
    ax = s.ax

    centre = M + CW / 2 - 2.5
    _, base = s.single(centre, 5.0, "MARCA DE MORDIDA IDENTIFICADA",
                       ["Pele íntegra, com impressão dentária visível"], gap_after=0.62, fc=LIGHT)

    top_row, _ = s.row([
        (X1, CW3, "1º — DOCUMENTAR", ["foto com escala métrica", "e iluminação ortogonal", "(ângulo de 90°)"], {"fc": GREEN}),
        (X2, CW3, "2º — COLETAR DNA", ["swab estéril umedecido", "em água destilada, antes", "de qualquer produto"], {"fc": GREEN}),
        (X3, CW3, "3º — MOLDAR", ["silicone de adição", "sobre a lesão,", "após o registro"], {"fc": GREEN}),
    ], gap_after=0.44)
    for xx, rad in ((X1 + CW3 / 2, 0.10), (X2 + CW3 / 2, 0.0), (X3 + CW3 / 2, -0.10)):
        arrow(ax, (centre + 2.5, base - 0.04), (xx, top_row + 0.02), rad=rad, lw=1.0)

    s.row([
        (M, HALF, "O QUE DESTRÓI O VESTÍGIO (distratores da prova)",
         ["✗ gesso aplicado direto sobre a pele (Q68-A)",
          "✗ swab a seco antes de fotografar (Q68-C)",
          "✗ moldagem sem registro fotográfico prévio (Q68-D)",
          "✗ caneta demarcando contornos (Q68-E)",
          "✗ gaze com álcool, que apaga a saliva (Q70-A)",
          "✗ talco forense sobre a lesão (Q70-D)",
          "✗ bisturi raspando a pele (Q70-E)",
          "✗ lavar o alimento em água corrente (Q69-B)",
          "✗ cortar a região mordida e guardar em álcool (Q69-E)"], {"fc": RED, "fs": 7.2}),
        (XH2, HALF, "CADEIA DE CUSTÓDIA — O QUE SE PERDE SEM ELA",
         ["• fotografia não assinada pelo perito e material mal",
          "  acondicionado quebram a cadeia (Q72)",
          "• consequência: perda do valor probatório,",
          "  com risco de contaminação (Q72-C)",
          "• autenticação por software não sana a falha (Q72-D)",
          "• boa resolução não substitui o registro formal (Q72-E)",
          "",
          "Comparação com o suspeito (Q71): sobreposição digital de",
          "cada marca com o MESMO modelo dentário, comparando",
          "espaçamento intercanino e padrão de arcada."], {"fc": CREAM, "fs": 7.2}),
    ], gap_after=0.30)

    s.single(M, CW, "REGRA DE OURO",
             ["Documentar antes de coletar. Coletar antes de manipular. Registrar quem coletou, quando e onde.",
              "Vestígio sem cadeia de custódia é vestígio sem valor — e, na prova, a alternativa que promete "
              "“boa resolução” ou “software que autentica” é sempre o distrator."], fc=BLUE, fs=7.6)
    fim(s, "ordem2_esquema_4_mordida.png")


# =====================================================================================
# 5 — MAPA: DEONTOLOGIA (LEI 5.081, ÉTICA E PUBLICIDADE)
# =====================================================================================
def esquema_5():
    s = Sheet("ESQUEMA 5 — Deontologia odontológica: o que a lei permite, exige e proíbe",
              "Mapa conceitual de duas camadas. Eixos A1 (Lei nº 5.081/1966) e A2 (Código de Ética), com "
              "A5. Cobre Q41-Q46, Q56, Q57 e Q78-Q80 — o bloco de abertura do caderno.")
    ax = s.ax

    s.row([
        (M, HALF, "CAMADA LEGAL — LEI Nº 5.081/1966 (A1)",
         ["PERMITE / EXIGE",
          "✓ prescrever e atestar na área de atuação (Q42, Q44)",
          "✓ atuar como perito judicial em matéria odontológica (Q46)",
          "✓ atender fora do consultório, com higiene e",
          "   segurança (Q43)",
          "✓ prestar socorro e comunicar o CRO (Q41)",
          "LIMITES",
          "✗ não há exigência de especialização em Odontologia",
          "   Legal para ser perito (Q46-D é distrator)",
          "✗ não há limite de 48 h para atestado (Q44-D)",
          "✗ não há exigência de autorização do CRO para",
          "   atuar como perito (Q46-A)"], {"fc": GREEN, "fs": 7.2}),
        (XH2, HALF, "CAMADA ÉTICA — CÓDIGO DE ÉTICA (A2)",
         ["PROÍBE",
          "✗ publicidade sensacionalista e autopromocional (Q78)",
          "✗ “antes e depois” com promessa de resultado",
          "✗ divulgar dados clínicos ou de processo (Q79)",
          "✗ criticar publicamente outro profissional (Q80)",
          "✗ divulgar imagem de paciente sem autorização (Q57)",
          "EXIGE",
          "✓ sigilo profissional, inclusive na perícia",
          "✓ respeito e ausência de concorrência desleal",
          "✓ imparcialidade ao auxiliar o conselho (Q57-IV)"], {"fc": RED, "fs": 7.2}),
    ], gap_after=0.34)

    s.single(M, CW, "O QUE A PROVA CHAMA DE “FALTA ÉTICA” (Q78, Q79, Q80)",
             ["Q78 — “melhor especialista da cidade” + antes e depois  →  publicidade sensacionalista e "
              "autopromocional (B).",
              "Q79 — entrevista à imprensa com características odontológicas do paciente  →  falta ética grave "
              "por violação de sigilo (A).",
              "Q80 — crítica pública ao tratamento de colega em rede social  →  desrespeito e concorrência "
              "desleal (B)."], fc=CREAM, fs=7.6)

    s.row([
        (M, HALF, "ATRIBUIÇÕES EM CENA (Q41-Q43)",
         ["• reação adversa a anestésico: socorrer e registrar;",
          "  suspender a clínica por tempo indeterminado é",
          "  desproporcional (Q41-III é distrator)",
          "• prescrição: antibiótico, analgésico e AINE no",
          "  âmbito odontológico (Q42)",
          "• atendimento extramuros é lícito, com biossegurança"], {"fc": LIGHT, "fs": 7.2}),
        (XH2, HALF, "PONTO DE ATENÇÃO DECLARADO (ressalva 9.2 do [AT])",
         ["Há tensão interna no caderno: a Q61 considera que o perito",
          "NÃO deve indicar imperícia/negligência/imprudência, mas a",
          "Q51 admite expressamente essa análise.",
          "Não é erro deste esquema: é divergência entre duas questões",
          "da mesma prova, registrada no relatório [AT] e mantida aqui",
          "como está, com o gabarito oficial de cada uma."], {"fc": GREY, "fs": 7.2}),
    ], gap_after=0.26)
    fim(s, "ordem2_esquema_5_deontologia.png")


if __name__ == "__main__":
    print("gerando esquemas da Pasta de Ordem II…")
    esquema_1()
    esquema_2()
    esquema_3()
    esquema_4()
    esquema_5()
    print("pronto")
