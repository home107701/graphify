# -*- coding: utf-8 -*-
"""
MÓDULO C — ESQUEMAS VISUAIS (PNG) — Medicina Legal, UNICAMP/FUNCAMP 2026.

Layout em coordenadas de POLEGADA (1 unidade = 1 in), com tela virtualmente alta e
recorte final pelo conteúdo desenhado. Assim nenhuma caixa estoura, e o tamanho da
fonte permanece constante e legível.

Fontes: [PV] prova FUNCAMP 064/2026 (Q1-Q40, S1-S3) e [AT] análise temática v2.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
import os

OUT = os.path.dirname(os.path.abspath(__file__))
INK, MUTED, GRID, ACC = "#1b1b1b", "#555555", "#cfc9bf", "#821f1f"
LIGHT, GREEN, RED, CREAM, GREY = "#f4f2ee", "#eaf1ea", "#faeeee", "#fbf7ef", "#f1f1f1"

plt.rcParams["font.family"] = "DejaVu Sans"

W = 13.4            # largura útil total (in)
M = 0.42            # margem lateral
CW = W - 2 * M      # largura do conteúdo
TALL = 40.0         # altura virtual; recortada ao final

LINE = 0.152        # entrelinha (in) para fs 8
TITLE = 0.235       # altura reservada ao título do cartão
PAD = 0.105         # respiro interno


def char_w(fs):
    return 0.50 * fs / 72.0


def card(ax, x, ytop, w, title, lines, fs=8.0, tfs=8.8, fc="white", title_color=INK, ec=INK):
    """Cartão com altura automática. Devolve (y_bottom, y_center)."""
    h = PAD * 2 + TITLE + len(lines) * LINE
    y0 = ytop - h
    ax.add_patch(FancyBboxPatch((x, y0), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.09",
                                linewidth=1.0, edgecolor=ec, facecolor=fc, zorder=3))
    ax.text(x + w / 2, ytop - PAD - TITLE * 0.45, title, ha="center", va="center",
            fontsize=tfs, fontweight="bold", color=title_color, zorder=4)
    yy = ytop - PAD - TITLE * 0.45 - 0.115 - LINE * 0.55
    for ln in lines:
        ax.text(x + 0.13, yy, ln, ha="left", va="center", fontsize=fs, color=INK, zorder=4)
        yy -= LINE
    return y0, y0 + h / 2


def arrow(ax, p1, p2, rad=0.0, lw=1.15):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=10, linewidth=lw,
                                 color=INK, connectionstyle=f"arc3,rad={rad}", zorder=2,
                                 shrinkA=2, shrinkB=2))


class Sheet:
    def __init__(self, title, subtitle):
        self.fig = plt.figure(figsize=(W, TALL), dpi=190)
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, W)
        self.ax.set_ylim(0, TALL)
        self.ax.axis("off")
        self.ax.text(M * 0.6, TALL - 0.42, title, fontsize=15.5, fontweight="bold",
                     color=INK, va="top")
        self.ax.text(M * 0.6, TALL - 0.86, subtitle, fontsize=8.6, color=MUTED, va="top")
        self.y = TALL - 1.34   # cursor: topo do próximo elemento

    def single(self, x, w, title, lines, gap_after=0.30, **kw):
        """Cartão único: devolve (topo, base) e avança o cursor."""
        top = self.y
        yb, _ = card(self.ax, x, top, w, title, lines, **kw)
        self.y = yb - gap_after
        return top, yb

    def row(self, specs, gap_after=0.30):
        """specs: [(x, w, title, lines, kwargs)] — alinha pelo topo. Devolve (topo, base)."""
        top = self.y
        bottoms = [card(self.ax, x, top, w, t, l, **kw)[0] for x, w, t, l, kw in specs]
        self.y = min(bottoms) - gap_after
        return top, min(bottoms)

    def finish(self, name):
        bottom = self.y - 0.10
        self.ax.text(M * 0.6, bottom + 0.16,
                     "Fonte: [PV] prova FUNCAMP/UNICAMP 064/2026, Q1-Q40 e S1-S3; [AT] análise temática v2. "
                     "Material de estudo — requer revisão humana especializada.",
                     fontsize=6.9, color="#777", va="center")
        bottom = bottom - 0.06
        self.ax.set_ylim(bottom, TALL)
        self.fig.set_size_inches(W, TALL - bottom)
        self.fig.savefig(os.path.join(OUT, name), facecolor="white")
        plt.close(self.fig)
        print("  ok:", name, f"{W:.1f} x {TALL - bottom:.1f} in")


X1, X2, X3 = M, M + CW / 3 + 0.10, M + 2 * (CW / 3 + 0.10)
CW3 = CW / 3 - 0.20
HALF = (CW - 0.30) / 2
XH2 = M + HALF + 0.30


# ======================================================================================
# 1 — MECANISMO DE AÇÃO VULNERANTE
# ======================================================================================
def esquema_1():
    s = Sheet("ESQUEMA 1 — Mecanismo de ação vulnerante a partir da morfologia da ferida",
              "Fluxo decisório. Regra central: sem o instrumento, a morfologia classifica o MECANISMO, "
              "não individualiza o AGENTE (Q26, Q27, Q40).")

    centre = M + CW / 2 - 2.35
    _, top = s.single(centre, 4.70, "FERIDA / LESÃO CUTÂNEA",
                      ["Há solução de continuidade da pele?"], gap_after=0.72, fc=LIGHT)

    y_branch, _ = s.row([
        (X1, CW3, "BORDAS REGULARES",
         ["• nítidas e limpas", "• sem pontes de tecido", "• extensão > profundidade"], {}),
        (X2, CW3, "BORDAS IRREGULARES",
         ["• escoriações nas margens", "• fundo irregular", "• PONTES de tecido íntegro"], {}),
        (X3, CW3, "ORIFÍCIO CIRCULAR",
         ["• orla de escoriação", "• halo de enxugo", "• trajeto profundo"], {}),
    ], gap_after=0.62)

    for xx, rad in ((X1 + CW3 / 2, 0.10), (X2 + CW3 / 2, 0.0), (X3 + CW3 / 2, -0.10)):
        arrow(s.ax, (centre + 2.35, top - 0.06), (xx, y_branch + 0.03), rad=rad)

    y_next, _ = s.row([
        (X1, CW3, "AÇÃO CORTANTE",
         ["Gume afiado, sem peso nem ponta.", "Corte limpo, sem contusão.",
          "Ex.: bisturi, lâmina.", "[Q26-I]"], {"fc": GREEN}),
        (X2, CW3, "AÇÃO CONTUNDENTE",
         ["Superfície, pressão ou atrito.", "Sem gume e sem ponta.",
          "Ferida contusa e escoriação.", "[Q26-II, Q33, Q40]"], {"fc": GREEN}),
        (X3, CW3, "AÇÃO PERFUROCORTANTE",
         ["Ponta + gume (arma branca).", "Entrada circular com halo.",
          "Não individualiza a arma.", "[Q26-III]"], {"fc": GREEN}),
    ], gap_after=0.62)

    for xx in (X1 + CW3 / 2, X2 + CW3 / 2, X3 + CW3 / 2):
        arrow(s.ax, (xx, y_next + 0.05), (xx, y_next - 0.55))

    s.row([
        (X1, CW * 0.615, "DESDOBRAMENTOS QUE A PROVA COBRA",
         ["ATRITO TANGENCIAL → escoriações paralelas e sentido do deslizamento (Q27)",
          "PERFURANTE → solução puntiforme, sem gume (Q40, distrator)",
          "CORTOCONTUNDENTE → peso + borda, não é gume puro (Q26, distrator)",
          "CONTUNDENTE → equimose (infiltração) ≠ hematoma (coleção) ≠ livor (Q25)"],
         {"fc": CREAM}),
        (XH2 + 0.30, CW * 0.375 - 0.30, "ARMADILHAS DE PROVA",
         ["Trocar equimose por hematoma.", "Prometer individualizar o instrumento.",
          "Ler lesão como incisa sem gume.", "Confundir cortante com cortocontundente."],
         {"fc": RED}),
    ], gap_after=0.66)

    s.single(M, CW, "LIMITE TÉCNICO — o que a morfologia permite concluir (Q26, Q27, Q40)",
           ["PERMITE: classificar o mecanismo de ação e estimar compatibilidade com a dinâmica.",
            "NÃO PERMITE: identificar o objeto específico. Sem o instrumento, a conclusão é de "
            "COMPATIBILIDADE, nunca de individualização do agente."], fc=GREY, fs=8.2)
    s.finish("esquema_1_mecanismo_vulnerante.png")


# ======================================================================================
# 2 — ASFIXIOLOGIA
# ======================================================================================
def esquema_2():
    s = Sheet("ESQUEMA 2 — Asfixiologia: o sulco cervical como chave do diagnóstico diferencial",
              "Quadro comparativo. A morfologia do sulco separa os três mecanismos (Q21, Q38).")
    ax = s.ax

    nomes = ["ENFORCAMENTO", "ESTRANGULAMENTO POR LAÇO", "ESGANADURA"]
    rows = [
        ("Direção do sulco", ("OBLÍQUO e ASCENDENTE", "HORIZONTAL", "Sem sulco de laço")),
        ("Continuidade", ("Interrompido no NÓ", "COMPLETO, circunda o pescoço", "Marcas de dedos / unhas")),
        ("Nível anatômico", ("ACIMA da cartilagem tireoide", "Ao nível da tireoide", "Região cervical anterior")),
        ("Elemento externo", ("Laço + ponto de suspensão", "Laço sem suspensão", "Ação manual")),
        ("Achado interno", ("Infiltração de planos profundos", "Infiltração hemorrágica profunda", "Fraturas de cornos")),
        ("Resultado na prova", ("Q21 [GB] D", "Q38 [GB] B", "Q21-A (distrator)")),
    ]

    label_w = 1.95
    col_w = (CW - label_w) / 3
    cx = lambda i: M + label_w + col_w * i + col_w / 2

    ytop = s.y
    hh = 0.44
    ax.add_patch(Rectangle((M, ytop - hh), CW, hh, facecolor=INK, edgecolor=INK, zorder=3))
    ax.text(M + label_w / 2, ytop - hh / 2, "CRITÉRIO", ha="center", va="center",
            fontsize=8.4, fontweight="bold", color="white", zorder=4)
    for i, nome in enumerate(nomes):
        ax.text(cx(i), ytop - hh / 2, nome, ha="center", va="center", fontsize=8.2,
                fontweight="bold", color="white", zorder=4)

    rh = 0.62
    y = ytop - hh
    for i, (label, vals) in enumerate(rows):
        y -= rh
        bg = "#faf8f4" if i % 2 == 0 else "white"
        ax.add_patch(Rectangle((M, y), CW, rh, facecolor=bg, edgecolor=GRID, linewidth=0.6, zorder=2))
        ax.text(M + label_w / 2, y + rh / 2, label, ha="center", va="center",
                fontsize=8.0, fontweight="bold", color=ACC, zorder=4)
        for j, v in enumerate(vals):
            ax.text(cx(j), y + rh / 2, v, ha="center", va="center",
                    fontsize=7.8, color=INK, zorder=4)

    for i in range(4):
        xx = M + label_w + i * col_w
        ax.plot([xx, xx], [y, ytop], color=GRID, lw=0.8, zorder=3)
    ax.plot([M, M + CW], [y, y], color=GRID, lw=0.8, zorder=3)

    s.y = y - 0.60
    s.single(M, CW, "REGRA DE OURO",
             ["Oblíquo e ascendente → enforcamento.     Horizontal e completo → estrangulamento por laço.     "
              "Sem sulco de laço → esganadura.",
              "Cuidado: a ausência de elementos da cena impede definir a dinâmica — a conclusão fica na "
              "COMPATIBILIDADE, que é exatamente o que Q21 e Q38 cobram."], fc=CREAM, fs=8.2)
    s.finish("esquema_2_asfixiologia.png")


# ======================================================================================
# 3 — CRONOTANATOGNOSE
# ======================================================================================
def esquema_3():
    s = Sheet("ESQUEMA 3 — Cronotanatognose: linha do tempo e método integrado",
              "Fenômenos cadavéricos e putrefação na estimativa do intervalo pós-morte (Q23, Q31, Q32, Q36).")
    ax = s.ax

    y = s.y - 1.62
    ax.plot([M, M + CW], [y, y], color=INK, lw=1.5, zorder=1)
    etapas = [("0 – 2 h", "Resfriamento", "corporal"), ("2 – 8 h", "Rigidez", "instala-se"),
              ("8 – 24 h", "Livores", "fixam-se"), ("1 – 3 dias", "Mancha verde", "cromático"),
              ("3 – 7 dias", "Enfisema", "gasoso"), ("+ 7 dias", "Liquefação", "coliquativo")]
    step = CW / 6
    for i, (lbl, a, b) in enumerate(etapas):
        cx = M + step * i + step / 2
        ax.plot([cx, cx], [y - 0.16, y + 0.16], color=INK, lw=2, zorder=2)
        ax.add_patch(FancyBboxPatch((cx - 0.78, y + 0.40), 1.56, 0.98,
                                    boxstyle="round,pad=0.02,rounding_size=0.09",
                                    facecolor=LIGHT, edgecolor=INK, linewidth=0.9, zorder=3))
        ax.text(cx, y + 1.22, lbl, ha="center", va="center", fontsize=8.3,
                fontweight="bold", color=INK, zorder=4)
        ax.text(cx, y + 0.86, a, ha="center", va="center", fontsize=7.4, color="#333", zorder=4)
        ax.text(cx, y + 0.58, b, ha="center", va="center", fontsize=7.4, color="#333", zorder=4)

    ax.text(M, y - 0.55,
            "Abióticos imediatos → consecutivos → transformativos (putrefação; conservadores: adipocera e mumificação).",
            fontsize=7.8, color=MUTED, va="center")

    s.y = y - 1.05
    s.row([
        (M, HALF, "MÉTODO CORRETO — análise integrada (Q23-B, Q32-C)",
         ["1. Analisar os fenômenos de forma INTEGRADA.",
          "2. Ponderar temperatura e condições ambientais.",
          "3. Considerar as características do cadáver.",
          "4. Confrontar com os dados circunstanciais.",
          "5. Concluir por INTERVALO, com margem de erro.",
          "Nenhum fenômeno isolado define o IPM."], {"fc": GREEN}),
        (XH2, HALF, "ERROS QUE A PROVA PUNE",
         ["✗ Rigidez como fenômeno de maior precisão.",
          "✗ Temperatura como critério único e decisivo.",
          "✗ Último avistamento como início do IPM.",
          "✗ Fenômeno mais avançado como limite mínimo.",
          "✗ Ausência de putrefação como limite máximo.",
          "✗ Livor cadavérico confundido com equimose."], {"fc": RED}),
    ], gap_after=0.60)

    s.single(M, CW, "PUTREFAÇÃO — SEQUÊNCIA CLÁSSICA (Q31: distensão, protusão ocular e lingual)",
           ["1. CROMÁTICO → mancha verde abdominal.       2. ENFISEMATOSO → produção e acúmulo de gases.",
            "3. COLIQUATIVO → liquefação das partes moles.       4. ESQUELETIZAÇÃO → redução a ossos.",
            "A Q31 descreve o período ENFISEMATOSO, pela produção gasosa, e não o cromático inicial."],
           fc=CREAM, fs=8.2)
    s.finish("esquema_3_cronotanatognose.png")


# ======================================================================================
# 4 — IDENTIFICAÇÃO HUMANA
# ======================================================================================
def esquema_4():
    s = Sheet("ESQUEMA 4 — Identificação humana: hierarquia dos métodos",
              "Árvore hierárquica e fluxo de decisão em desastre de massa (Q16, Q17, Q18, Q29, Q39 e S3).")

    centre = M + CW / 2 - 2.05
    _, top = s.single(centre, 4.10, "IDENTIFICAÇÃO HUMANA",
                      ["Corpo, fragmento ou ossada sem reconhecimento visual"],
                      gap_after=0.72, fc=LIGHT)

    y_branch, _ = s.row([
        (M, HALF, "MÉTODOS PRIMÁRIOS — alta individualização",
         ["• PAPILOSCOPIA (impressões digitais)",
          "• ODONTOLOGIA LEGAL (arcada dentária)",
          "• DNA (perfil genético)",
          "• Características ósseas e implantes",
          "São os que sustentam identificação POSITIVA.",
          "[Q16, Q18, Q29, Q39]"], {"fc": GREEN}),
        (XH2, HALF, "MÉTODOS SECUNDÁRIOS — apoio",
         ["• Perfil biológico: sexo, idade, estatura,",
          "  afinidade populacional (antropologia)",
          "• Tatuagens, cicatrizes, sinais particulares",
          "• Vestimentas e objetos pessoais",
          "• Reconhecimento visual por familiares",
          "NÃO individualizam isoladamente. [Q17]"], {"fc": CREAM}),
    ], gap_after=0.62)

    for xx, rad in ((M + HALF / 2, 0.10), (XH2 + HALF / 2, -0.10)):
        arrow(s.ax, (centre + 2.05, top - 0.06), (xx, y_branch + 0.03), rad=rad)

    s.single(M, CW, "O QUE O PERFIL BIOLÓGICO PODE E NÃO PODE FAZER (Q17)",
           ["PODE: restringir o universo de possibilidades; excluir hipóteses incompatíveis; orientar "
            "comparações individualizadoras.",
            "NÃO PODE: estabelecer a identidade; confirmar por coincidência de quatro parâmetros; servir de "
            "elemento confirmatório.",
            "Conclusão correta: o perfil biológico é ferramenta de TRIAGEM, não de identificação positiva."],
           fc=GREY, fs=8.2, gap_after=0.35)

    s.row([
        (M, HALF, "CONTEXTO DVI / INTERPOL (Q39)",
         ["• Comparar dados ante mortem × post mortem.",
          "• Resultados concordantes de métodos primários",
          "  aplicáveis sustentam a identificação.",
          "• Genética inconclusiva por degradação NÃO",
          "  invalida os demais métodos primários."], {"fc": GREEN}),
        (XH2, HALF, "ESCOLHA DO MÉTODO PELO ESTADO DO CORPO",
         ["Decomposto (Q16) → papiloscopia é primário.",
          "Carbonizado (Q18) → DNA de alta confiabilidade.",
          "Múltiplas vítimas (Q29) → usar o que estiver",
          "  disponível e aplicável, sempre AM × PM.",
          "Nunca: reconhecimento visual como prioritário."], {"fc": CREAM}),
    ], gap_after=0.60)

    s.single(M, CW, "ARMADILHA CENTRAL",
           ["Confundir COMPATÍVEL com IDENTIFICADO. Compatibilidade antropológica não é identidade; "
            "método secundário não substitui primário.",
            "Em desastre de massa: organizar o exame, numerar, documentar e preservar os vestígios antes de comparar (S3)."],
           fc=RED, fs=8.2)
    s.finish("esquema_4_identificacao_humana.png")


# ======================================================================================
# 5 — LIMITES DO LAUDO
# ======================================================================================
def esquema_5():
    s = Sheet("ESQUEMA 5 — Limites do laudo pericial: o que o médico-legista pode e não pode concluir",
              "Mapa conceitual. B1 é o eixo de maior peso entre as alternativas corretas do [AT]: 10 de 40.")
    ax = s.ax

    band_h = 0.50
    ax.add_patch(Rectangle((M, s.y - band_h), HALF, band_h, facecolor=GREEN, edgecolor="#9fbf9f",
                           linewidth=0.8, zorder=2))
    ax.add_patch(Rectangle((XH2, s.y - band_h), HALF, band_h, facecolor=RED, edgecolor="#d3a5a5",
                           linewidth=0.8, zorder=2))
    ax.text(M + HALF / 2, s.y - band_h / 2, "ESFERA TÉCNICO-MÉDICA — competência do perito",
            ha="center", va="center", fontsize=9.4, fontweight="bold", color="#2f5d3a", zorder=4)
    ax.text(XH2 + HALF / 2, s.y - band_h / 2, "ESFERA JURÍDICO-PENAL — competência do juízo",
            ha="center", va="center", fontsize=9.4, fontweight="bold", color=ACC, zorder=4)
    s.y -= band_h + 0.30

    s.row([
        (M, HALF, "O PERITO DEVE",
         ["• Descrever os achados objetivos.",
          "• Analisar criticamente narrativa e elementos.",
          "• Estabelecer a causa médica da morte.",
          "• Fundamentar nexo e dinâmica em termos de",
          "  COMPATIBILIDADE ou incompatibilidade.",
          "• Explicitar o raciocínio e as limitações.",
          "  [Q11, Q15, Q19, Q20, Q24, Q37]", ""], {}),
        (XH2, HALF, "O PERITO NÃO DEVE",
         ["• Afirmar dolo ou culpa.",
          "• Tipificar a conduta (homicídio, feminicídio).",
          "• Definir imputabilidade penal.",
          "• Apontar autoria do fato.",
          "• Subordinar a conclusão à hipótese policial.",
          "• Concluir sobre o que não examinou.",
          "  [Q12, Q20, Q28, Q30, Q37]", ""], {}),
    ], gap_after=0.60)

    s.single(M, CW, "ESPÉCIES DE DOCUMENTO PERICIAL E MOMENTO DE ELABORAÇÃO (Q11, Q19, S1-S3)",
           ["LAUDO → descrição + resposta a quesitos + conclusão técnico-científica: é o documento do exame de "
            "corpo de delito.",
            "PARECER → opinião técnico-científica sobre matéria, sem corpo de delito.     ATESTADO → afirma estado "
            "de saúde.     DECLARAÇÃO → registro sumário.",
            "Elaborar somente APÓS reunir os elementos técnicos necessários, inclusive os exames complementares (Q19)."],
           fc=CREAM, fs=8.2, gap_after=0.35)

    s.single(M, CW, "FIGURAS AUXILIARES E ATORES DO ATO PERICIAL (Q14)",
           ["PERITO OFICIAL → integrante do quadro permanente do órgão.      PERITO AD HOC → designado para ato "
            "específico, quando não há oficial.",
            "ASSISTENTE TÉCNICO → indicado pela PARTE, não pelo juízo.      CONSULTOR → auxiliar eventual do juízo.",
            "PERÍCIA PSIQUIÁTRICA → avalia imputabilidade e fornece elementos técnicos; não decide a "
            "responsabilidade (Q12, Q13)."],
           fc=GREY, fs=8.2, gap_after=0.35)

    s.single(M, CW, "REGRA SÍNTESE PARA PROVA",
           ["O perito responde O QUE ACONTECEU e COMO, em linguagem técnica e com limites declarados. "
            "Quem responde POR QUE JURIDICAMENTE é o juízo.",
            "Sempre que a alternativa propor 'concluir pela imputabilidade', 'tipificar', 'afirmar autoria' ou "
            "'acolher a hipótese da autoridade', ela é distratora."],
           fc=RED, fs=8.2)
    s.finish("esquema_5_limites_laudo.png")


if __name__ == "__main__":
    for fn in (esquema_1, esquema_2, esquema_3, esquema_4, esquema_5):
        fn()
    print("pronto")
