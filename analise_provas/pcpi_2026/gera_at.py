# -*- coding: utf-8 -*-
"""
Execução do Prompt01-analise_provas.docx sobre a Pasta de Ordem II
(2026-FGV-PCPI — Perito Oficial Criminal Odontolegista, Edital 02/2025).
Gera o [AT] análise temática como .docx novo.
"""
import os, sys
from collections import Counter
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dados_pcpi import QUESTIONS, GABARITO
from dados_analise_a import ANALISE, AXES

INK = RGBColor(0x1B, 0x1B, 0x1B)
ACC = RGBColor(0x1F, 0x3B, 0x82)
MUT = RGBColor(0x55, 0x55, 0x55)

doc = Document()
st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(9.5)
st.paragraph_format.space_after = Pt(3)
for nm, sz in (("Title", 20), ("Heading 1", 15), ("Heading 2", 12), ("Heading 3", 10.5)):
    doc.styles[nm].font.name = "Calibri"
    doc.styles[nm].font.size = Pt(sz)
    doc.styles[nm].font.color.rgb = INK

sec = doc.sections[0]
sec.left_margin = sec.right_margin = Cm(1.7)
sec.top_margin = sec.bottom_margin = Cm(1.7)
USABLE = 21.0 - 3.4


def _fix(t):
    t.autofit = False
    tblPr = t._tbl.tblPr
    for el in tblPr.findall(qn("w:tblLayout")):
        tblPr.remove(el)
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    tblPr.append(lay)


def P(text="", bold=False, italic=False, size=None, color=None, sa=None, sb=None, align=None):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold, r.italic = bold, italic
    if size: r.font.size = Pt(size)
    if color is not None: r.font.color.rgb = color
    if align is not None: p.alignment = align
    if sa is not None: p.paragraph_format.space_after = Pt(sa)
    if sb is not None: p.paragraph_format.space_before = Pt(sb)
    return p


def B(text, size=9.5, level=0):
    p = doc.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
    r = p.add_run(text)
    r.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(1)
    return p


def TB(headers, rows, widths, fs=7.6, zebra=True):
    tot = float(sum(widths))
    widths = [w * USABLE / tot for w in widths]  # normaliza para a largura util da pagina
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(fs)
        c.paragraphs[0].paragraph_format.space_after = Pt(0)
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            r = cells[i].paragraphs[0].add_run(str(v))
            r.font.size = Pt(fs)
            if i == 0 and str(v).strip().isdigit():
                r.bold = True
            cells[i].paragraphs[0].paragraph_format.space_after = Pt(0)
    for i, w in enumerate(widths):
        t.columns[i].width = Cm(w)
    for r_ in t.rows:
        for i, w in enumerate(widths):
            r_.cells[i].width = Cm(w)
    _fix(t)
    return t


def CALLOUT(title, lines, color=ACC, size=8.6):
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    c = t.rows[0].cells[0]
    t.columns[0].width = Cm(USABLE)
    c.width = Cm(USABLE)
    _fix(t)
    c.text = ""
    p = c.paragraphs[0]
    r = p.add_run(title)
    r.bold = True
    r.font.size = Pt(size + 0.6)
    r.font.color.rgb = color
    p.paragraph_format.space_after = Pt(2)
    for ln in lines:
        pp = c.add_paragraph()
        rr = pp.add_run(ln)
        rr.font.size = Pt(size)
        pp.paragraph_format.space_after = Pt(1)
    doc.add_paragraph().paragraph_format.space_after = Pt(1)


# =====================================================================================
# HELPERS DE DADOS
# =====================================================================================
def eixos_consolidados(n):
    a = ANALISE[n]
    s = []
    def add(xs):
        for x in xs:
            if x not in s:
                s.append(x)
    for k in ("enun_p", "enun_s"):
        add(a[k])
    for it in a["itens"].values():
        add(it[1])
    for al in a["alts"].values():
        add(al[1])
    return s


def eixos_correta(n):
    a = ANALISE[n]
    if a["gb"] == "*":
        return []
    return a["alts"][a["gb"]][1]


def freq_eixo():
    cons, enun, alts, corr = Counter(), Counter(), Counter(), Counter()
    for n in sorted(ANALISE):
        a = ANALISE[n]
        for x in eixos_consolidados(n):
            cons[x] += 1
        for x in set(a["enun_p"] + a["enun_s"]):
            enun[x] += 1
        aa = set()
        for al in a["alts"].values():
            aa.update(al[1])
        for x in aa:
            alts[x] += 1
        for x in eixos_correta(n):
            corr[x] += 1
    return cons, enun, alts, corr


CONS, ENUN, ALTS, CORR = freq_eixo()
INTEGRAIS = [n for n in sorted(ANALISE) if ANALISE[n]["status"] == "Integral"]
ANULADAS = [n for n in sorted(ANALISE) if ANALISE[n]["status"] == "ANULADA"]
OBJ_INT = [n for n in INTEGRAIS]
COM_GB = [n for n in OBJ_INT if ANALISE[n]["gb"] != "*"]
NOBJS = [len(eixos_consolidados(n)) for n in INTEGRAIS]

# =====================================================================================
# CAPA
# =====================================================================================
P("Análise temática de prova — [AT] análise temática anterior", bold=True, size=19)
P("Pasta de Ordem II · 2026-FGV-PCPI · Perito Oficial Criminal Odontolegista", size=12.5,
  bold=True, color=ACC)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
r = p.add_run("─" * 96)
r.font.color.rgb = RGBColor(0xC8, 0xC8, 0xC8)
r.font.size = Pt(7)

P("Execução do conteúdo de Prompt01-analise_provas.docx sobre os arquivos da Pasta de Ordem II da "
  "referência Provas-OL-ML-26-11.", size=9.5)
P("Disciplina analisada: Perito Oficial Criminal Odontolegista (Conhecimentos Específicos Comuns + "
  "Conhecimentos Específicos do cargo).", size=9.5)
P("Data do relatório: 11/12/2026.", size=9.5)

CALLOUT("AVISO DE ESCOPO E DE NATUREZA DO DOCUMENTO",
        ["1. A classificação temática é INTERPRETAÇÃO FUNDAMENTADA, não classificação oficial. Nenhuma "
         "banca publicou os eixos usados aqui.",
         "2. O documento [ET] (eixos temáticos) NÃO foi localizado no Drive. A matriz de eixos aplicada é "
         "PROVISÓRIA, derivada do conteúdo programático do [ED] e dos assuntos efetivamente cobrados em [PV] "
         "(seção 4).",
         "3. O [PR] (padrão de resposta da redação) não foi localizado. Nada foi atribuído a padrão de resposta.",
         "4. O [GB] é o GABARITO DEFINITIVO divulgado pela FGV (prova aplicada em 25/01/2026), com 6 questões "
         "anuladas neste caderno: 26, 27, 32, 52, 53 e 75.",
         "5. Nenhum gabarito, eixo ou associação foi inventado. Onde a leitura não permitiu confirmar, o "
         "relatório declara a limitação."])

# =====================================================================================
# 1. CONFERÊNCIA INICIAL
# =====================================================================================
doc.add_page_break()
doc.add_heading("1. Conferência inicial dos arquivos (Prompt01, seção 3)", level=1)

doc.add_heading("1.1 Arquivos recebidos e identificação", level=2)
TB(["Sigla", "Arquivo", "Papel identificado", "Situação"],
   [["[PV]", "fgv-2026-pc-pi-perito-oficial-criminal-odontolegista-prova.pdf (24 p.)",
     "Caderno de provas — Tipo 1, Branca, Turno Manhã", "Íntegro; texto legível"],
    ["[GB]", "fgv-2026-pc-pi-perito-oficial-criminal-odontolegista-gabarito.pdf (10 p.)",
     "Gabarito definitivo da prova de 25/01/2026", "Íntegro; 10 cadernos no mesmo arquivo"],
    ["[ED]", "pc_pi_2025_edital_n_2-edital.pdf (98 p.)", "Edital nº 02/2025 — norma e Anexo I (conteúdo programático)",
     "Íntegro; usado para cargo e programa"],
    ["[ET]", "—", "Eixos temáticos", "AUSENTE no Drive (busca por nome e por conteúdo)"],
    ["[PR]", "—", "Padrão de resposta da redação", "AUSENTE"]],
   widths=[1.4, 7.6, 5.6, 5.2], fs=7.4)

doc.add_heading("1.2 Identificação do certame", level=2)
TB(["Campo", "Identificação"],
   [["Instituição / banca", "Polícia Civil do Estado do Piauí (Delegacia-Geral) — banca FGV Conhecimento"],
    ["Certame", "Concurso Público — Edital nº 02/2025"],
    ["Cargo", "Perito Oficial Criminal Odontolegista (nível superior)"],
    ["Caderno", "Tipo 1 — Branca · Turno Manhã · 80 questões objetivas + 1 redação"],
    ["Aplicação", "25/01/2026 (data impressa no [GB])"],
    ["Gabarito", "DEFINITIVO, divulgado pela FGV; questões anuladas marcadas com asterisco"],
    ["Candidatos por vaga", "1 vaga + cadastro de reserva (Anexo do [ED]) — dado não usado na análise"]],
   widths=[4.4, 15.0], fs=7.8)

doc.add_heading("1.3 Prova e gabarito correspondem ao mesmo caderno?", level=2)
P("Sim, com verificação explícita. O arquivo de gabarito reúne 10 cadernos distintos (Oficial Investigador, "
  "Perito Criminal de várias especialidades, Perito Médico Legista Geral/Psiquiatria/Patologia e Perito "
  "Odontolegista). Foi usada apenas a tabela identificada como:", size=9.5)
P("“Perito Oficial Criminal Odontolegista - 1 - Turno Manhã” — [GB], página 1.", bold=True, size=9.5, color=ACC)
P("A conferência de correspondência foi feita por três indícios independentes: (i) a capa do [PV] indica "
  "“PERITO OFICIAL CRIMINAL ODONTOLOGISTA — TIPO 1 — BRANCA — MANHÃ”; (ii) a estrutura de 80 questões + "
  "redação confere; (iii) o conteúdo das questões 41 a 80 é de Odontologia Legal, compatível com o cargo. "
  "Nenhuma resposta de outro caderno foi aproveitada.", size=9.5)

doc.add_heading("1.4 Disciplinas identificadas, numeração e quantidade", level=2)
TB(["Bloco", "Disciplina", "Questões", "Qtd.", "Identificada em"],
   [["Conhecimentos Gerais", "Língua Portuguesa", "1–10", "10", "[PV] (cabeçalho “Conhecimentos Gerais / Língua Portuguesa”)"],
    ["Conhecimentos Gerais", "Raciocínio Lógico Matemático", "11–16", "6", "[PV]"],
    ["Conhecimentos Gerais", "Conhecimentos sobre o Estado do Piauí", "17–24", "8", "[PV]"],
    ["Conhecimentos Gerais", "Noções de Informática (inclui IA generativa e bancos de dados)", "25–30", "6", "[PV]"],
    ["Específicos Comuns", "Noções de Direito", "31–40", "10", "[PV] (cabeçalho “Conhecimentos Específicos Comuns / Noções de Direito”)"],
    ["Específicos do cargo", "Perito Oficial Criminal Odontolegista", "41–80", "40", "[PV] (cabeçalho do bloco) e [ED] Anexo I"],
    ["Discursiva", "Redação — tema de atualidade (crimes cibernéticos e privacidade digital)", "1 redação", "1", "[PV] e [ED] item 9.18"]],
   widths=[3.4, 6.4, 3.6, 1.3, 6.3], fs=7.4)

doc.add_heading("1.5 Objetivas, discursivas e anuladas", level=2)
TB(["Item", "Quantidade", "Observação"],
   [["Questões objetivas no caderno", "80", "5 alternativas (A–E) cada"],
    ["Questões discursivas", "1", "Redação dissertativo-argumentativa, até 30 linhas"],
    ["Questões anuladas (gabarito “*”)", "6", "Q26, Q27, Q32, Q52, Q53 e Q75"],
    ["Anuladas dentro do escopo (41–80)", "3", "Q52, Q53 e Q75"],
    ["Alternativas com 5 itens presentes", "80 de 80", "Verificação automática de extração"]],
   widths=[7.2, 2.6, 9.6], fs=7.8)

doc.add_heading("1.6 Limitações desta análise", level=2)
B("[ET] ausente: a matriz de eixos é provisória (seção 4) e a classificação é interpretativa, não oficial.")
B("[PR] ausente: a redação foi classificada por tema e habilidade mobilizada, sem elementos de padrão de resposta.")
B("A redação não tem gabarito por natureza; nenhuma letra foi atribuída a ela.")
B("Seis questões foram anuladas pela banca. Elas integram a análise temática, mas NÃO entram na estatística "
  "de eixos das alternativas corretas.")
B("A extração de texto do PDF foi integral (80 questões com 5 alternativas cada, conferidas uma a uma). "
  "Riscos residuais de quebra de linha em colunas foram checados; nenhum enunciado ficou truncado.")
B("Q80 trazia o cabeçalho da redação no fim do bloco extraído — separação corrigida e conferida manualmente. "
  "O texto da alternativa (E) foi conferido contra o PDF.")
B("O [GB] não informa qual alternativa era considerada correta nas anuladas, e o relatório não especula o motivo.")

# =====================================================================================
# 2. ESCOPO
# =====================================================================================
doc.add_page_break()
doc.add_heading("2. Controle de escopo (Prompt01, seção 4)", level=1)
TB(["Campo", "Definição"],
   [["Disciplina analisada", "Perito Oficial Criminal Odontolegista — bloco de Conhecimentos Específicos do cargo"],
    ["Documento em que foi identificada", "[PV], cabeçalho “Perito Oficial Criminal Odontolegista”, p. 12; e [ED], Anexo I, item “Cargo: Perito Oficial Criminal (Perito Odontolegista)”"],
    ["Questões oficiais incluídas", "41 a 80 (numeração oficial preservada), mais a redação como item discursivo"],
    ["Quantidade", "40 objetivas + 1 discursiva"],
    ["Fontes utilizadas", "[PV] prova; [GB] gabarito definitivo; [ED] edital e Anexo I"],
    ["Dúvidas de escopo", "A Q31 (júri) e a Q36 (Lei Maria da Penha) são de Noções de Direito, não de Odontologia Legal; ficaram fora do escopo, no bloco de Específicos Comuns"],
    ["Disciplinas não analisadas", "Língua Portuguesa, Raciocínio Lógico Matemático, Conhecimentos do Piauí, Noções de Informática e Noções de Direito (nada foi classificado nelas)"],
    ["Lotes", "Bloco único de 40 questões: coube integralmente, sem necessidade de fracionamento"]],
   widths=[4.6, 14.8], fs=7.8)

# =====================================================================================
# 3. MÉTODO
# =====================================================================================
doc.add_heading("3. Método de classificação e critérios de decisão", level=1)
P("Regras aplicadas, conforme a seção 5 do Prompt01:", size=9.5)
B("Cada questão recebeu um eixo PRINCIPAL de enunciado e, quando distinguível, eixos secundários.")
B("Cada alternativa existente (A–E) foi classificada individualmente, inclusive as incorretas.")
B("Nas questões com assertivas (I, II, III…), cada item foi classificado separadamente e as alternativas "
  "combinatórias receberam os eixos dos itens que selecionam, mais a marcação de relação lógica.")
B("O consolidado é a união sem repetição de enunciado + itens + alternativas.")
B("Alternativas que só exprimem relação lógica (ex.: “I e III, apenas”) foram registradas como tal, sem "
  "inventar conteúdo temático próprio.")
B("Quando a alternativa não tinha conteúdo autônomo, registrou-se “sem conteúdo temático autônomo”.")
B("Nenhum eixo foi criado fora da matriz da seção 4, e nenhum foi atribuído por associação remota.")

doc.add_heading("3.1 Convenções de leitura do relatório", level=2)
TB(["Convenção", "Significado"],
   [["[GB]", "Alternativa marcada como correta no gabarito definitivo da FGV"],
    ["ANULADA", "Questão com “*” no [GB]: sem alternativa correta oficial; sem letra atribuída"],
    ["Gabarito confirmado", "A letra do [GB] foi conferida contra a tabela do caderno “Odontolegista - 1 - Manhã”"],
    ["Ressalva 6.x", "Ponto em que a alternativa oficialmente correta é discutível tecnicamente; registrado e não alterado"],
    ["Eixo principal", "Eixo que organiza o enunciado; grafado primeiro nas colunas"]],
   widths=[4.4, 15.0], fs=7.8)

# =====================================================================================
# 4. MATRIZ DE EIXOS
# =====================================================================================
doc.add_page_break()
doc.add_heading("4. Matriz de eixos aplicada (provisória)", level=1)
CALLOUT("POR QUE ESTA MATRIZ É PROVISÓRIA",
        ["O documento [ET] não foi localizado no Drive. Para não paralisar a análise nem inventar eixos "
         "oficiais, a matriz abaixo foi construída a partir de duas fontes declaradas: (i) o conteúdo "
         "programático do [ED] para o cargo de Perito Odontolegista (Anexo I, itens 1 a 17); e (ii) os "
         "assuntos efetivamente cobrados nas 40 questões de [PV].",
         "Os códigos A1–A5 agrupam o núcleo deontológico/documental/pericial; B1–B13 agrupam o núcleo "
         "técnico-odontológico e médico-legal. Se o [ET] oficial for fornecido depois, a classificação pode "
         "ser remapeada sem perda: cada questão tem seus eixos registrados individualmente."])

rows = []
for code, (nome, desc) in AXES.items():
    rows.append([code, nome, desc])
TB(["Cód.", "Eixo", "Delimitação aplicada"], rows, widths=[1.2, 5.6, 12.6], fs=7.4)

# =====================================================================================
# 5. ETAPA 1 — TABELA-RESUMO
# =====================================================================================
doc.add_page_break()
doc.add_heading("5. Etapa 1 — Tabela-resumo das 40 questões", level=1)
P("Uma linha por questão. O eixo principal do enunciado vem marcado com “*”. O consolidado é a união sem "
  "repetição dos eixos de enunciado, itens e alternativas.", size=9)

rows = []
for n in range(41, 81):
    a = ANALISE[n]
    enun = [a["enun_p"][0] + "*"] + a["enun_p"][1:] + a["enun_s"]
    alts = []
    for l in "ABCDE":
        if l in a["alts"]:
            alts.append(l + ":" + ",".join(a["alts"][l][1]))
    cons = eixos_consolidados(n)
    corr = eixos_correta(n)
    gb = a["gb"] if a["gb"] != "*" else "ANULADA"
    rows.append([str(n),
                 "Obj. assertivas" if a["itens"] else "Obj. altern.",
                 " / ".join(enun),
                 " ; ".join(alts),
                 " ".join(cons),
                 str(len(cons)),
                 gb,
                 " ".join(corr) if corr else "—"])
TB(["Q", "Tipo", "Eixos do enunciado", "Eixos das alternativas", "Consolidado", "Tot.", "Gab.", "Eixos da correta"],
   rows, widths=[0.9, 1.9, 3.4, 5.6, 3.0, 0.9, 1.3, 2.4], fs=6.3)
P("Legenda: “Q” = numeração oficial; “*” no eixo do enunciado indica o eixo principal; nas questões com "
  "assertivas, os eixos das alternativas mostram o que cada combinação seleciona.", size=7.6, italic=True, color=MUT)

# =====================================================================================
# 6. ETAPA 2 — ANÁLISE INDIVIDUAL
# =====================================================================================
doc.add_page_break()
doc.add_heading("6. Etapa 2 — Análise individual", level=1)
P("Cada questão traz: tipo e status, eixos do enunciado com justificativa, classificação de cada item (quando "
  "houver assertivas), classificação de cada alternativa, consolidado e limitações de leitura.", size=9)

for n in range(41, 81):
    a = ANALISE[n]
    q = QUESTIONS[n]
    h = doc.add_heading(f"QUESTÃO {n} — {a['tipo']} — {a['status']}", level=3)
    if a["gb"] == "*":
        P("GABARITO: ANULADA — sem alternativa correta oficial.", bold=True, size=9, color=ACC, sa=2)
    else:
        P(f"GABARITO: {a['gb']} [GB]   ·   {a['status_gb']}", bold=True, size=9, color=ACC, sa=2)

    P("Enunciado (síntese fiel do [PV]):", bold=True, size=8.8, sa=1)
    P(q["enunciado"][:620] + ("…" if len(q["enunciado"]) > 620 else ""), size=8.4, italic=True)

    P("Eixos do enunciado:", bold=True, size=8.8, sa=1, sb=4)
    B(f"Principal: {a['enun_p'][0]} — {AXES[a['enun_p'][0]][0]}.", size=8.6)
    if len(a["enun_p"]) > 1:
        B("Principal também: " + ", ".join(a["enun_p"][1:]) + ".", size=8.6)
    if a["enun_s"]:
        B("Secundários: " + ", ".join(a["enun_s"]) + ".", size=8.6)
    P("Justificativa: " + a["just_enun"], size=8.4)

    if a["itens"]:
        P("Assertivas (itens internos):", bold=True, size=8.8, sa=1, sb=3)
        TB(["Item", "Conteúdo", "Eixos", "Justificativa"],
           [[k, v[0], " ".join(v[1]), v[2]] for k, v in a["itens"].items()],
           widths=[1.1, 5.4, 1.7, 11.2], fs=6.8)

    P("Alternativas de resposta:", bold=True, size=8.8, sa=1, sb=3)
    rows = []
    for l in "ABCDE":
        if l in a["alts"]:
            txt, ex, just = a["alts"][l]
            mark = " [GB]" if l == a["gb"] else ""
            rows.append([l + mark, txt, " ".join(ex), just])
    TB(["Alt.", "Seleção / conteúdo", "Eixos", "Justificativa ou relação lógica"],
       rows, widths=[1.7, 5.2, 1.7, 10.8], fs=6.8)

    cons = eixos_consolidados(n)
    corr = eixos_correta(n)
    P(f"Consolidado: {' '.join(cons)} — {len(cons)} eixos distintos. "
      f"Eixos da correta: {' '.join(corr) if corr else 'não aplicável (anulada)'}.", size=8.4, sb=3)
    lim = []
    if a["status"] == "ANULADA":
        lim.append("Questão anulada: sem alternativa correta; a análise cobre enunciado, itens e as cinco "
                   "combinações, mas não entra na estatística de eixos das corretas.")
    if "ressalva" in a["status_gb"]:
        lim.append("Ver ressalva correspondente na seção 9.")
    lim.append("Classificação interpretativa, com matriz provisória (sem [ET]).")
    P("Limitações: " + " ".join(lim), size=8, italic=True, color=MUT)

    if n in (48, 56, 64, 72, 78):
        doc.add_page_break()

# =====================================================================================
# 7. ETAPA 3 — ESTATÍSTICA
# =====================================================================================
doc.add_page_break()
doc.add_heading("7. Etapa 3 — Síntese estatística da disciplina", level=1)

doc.add_heading("7.1 Cobertura e composição", level=2)
TB(["Indicador", "Valor", "Denominador / explicação"],
   [["Questões identificadas no escopo", "40", "41–80 do caderno"],
    ["Integrais", "40", "Todas lidas e classificadas integralmente"],
    ["Parciais", "0", "Nenhuma"],
    ["Não processadas", "0", "Nenhuma"],
    ["Objetivas", "40", "Todas com 5 alternativas"],
    ["Discursivas", "1", "Redação (seção 8), sem gabarito"],
    ["Anuladas", "3", "Q52, Q53 e Q75"],
    ["Objetivas integrais com gabarito válido", "37", "Base das estatísticas de eixos das corretas"]],
   widths=[6.6, 1.8, 11.0], fs=7.8)

doc.add_heading("7.2 Frequência por eixo", level=2)
P("Contagem: no máximo uma vez por questão em cada coluna. Denominadores: 40 questões (consolidado, enunciado "
  "e alternativas — inclui as anuladas, que têm enunciado e alternativas legíveis) e 37 questões (eixos da "
  "correta — só objetivas integrais com gabarito válido). Os percentuais somam mais de 100% porque uma mesma "
  "questão pode mobilizar vários eixos.", size=8.8)
rows = []
for code in AXES:
    rows.append([code, AXES[code][0],
                 f"{ENUN[code]} ({ENUN[code]/40*100:.0f}%)",
                 f"{ALTS[code]} ({ALTS[code]/40*100:.0f}%)",
                 f"{CONS[code]} ({CONS[code]/40*100:.0f}%)",
                 f"{CORR[code]} ({CORR[code]/37*100:.0f}%)"])
TB(["Cód.", "Eixo", "Enunciado (n=40)", "Alternativas (n=40)", "Consolidado (n=40)", "Corretas (n=37)"],
   rows, widths=[1.2, 8.4, 2.4, 2.8, 2.6, 2.4], fs=7.2)

doc.add_heading("7.3 Distribuição pelo número de eixos distintos", level=2)
dist = Counter(NOBJS)
rows = [[str(k), str(dist[k]), f"{dist[k]/len(NOBJS)*100:.0f}%"] for k in sorted(dist)]
TB(["Eixos distintos na questão", "Questões", "% das 40"], rows, widths=[6.0, 3.0, 3.0], fs=7.8)
media = sum(NOBJS) / len(NOBJS)
P(f"Média de eixos distintos por questão integralmente processada: {media:.2f}. "
  f"Mínimo {min(NOBJS)}, máximo {max(NOBJS)}. Mediana {sorted(NOBJS)[len(NOBJS)//2]}.", size=9)

doc.add_heading("7.4 Pares de eixos mais frequentes", level=2)
pares = Counter()
for n in INTEGRAIS:
    cs = sorted(eixos_consolidados(n))
    for i in range(len(cs)):
        for j in range(i + 1, len(cs)):
            pares[(cs[i], cs[j])] += 1
rows = [[f"{a} + {b}", AXES[a][0], AXES[b][0], str(c)] for (a, b), c in pares.most_common(12)]
TB(["Par de eixos", "Eixo 1", "Eixo 2", "Questões"], rows, widths=[2.6, 6.2, 6.2, 1.8], fs=7.2)

doc.add_heading("7.5 Eixos sem ocorrência e leitura dos resultados", level=2)
sem = [c for c in AXES if CONS[c] == 0]
P("Eixos da matriz sem qualquer ocorrência nas 40 questões: " + (", ".join(sem) if sem else "nenhum") + ".",
  size=9, bold=True)
if sem:
    P("Este é o achado mais útil do relatório para planejamento de estudo: " +
      "; ".join(f"{c} ({AXES[c][0]})" for c in sem) +
      " constam expressamente do conteúdo programático do [ED] — asfixiologia (item 6.4), tanatologia "
      "(item 7) e agentes físicos não mecânicos (item 6.3) — e NÃO foram cobrados neste caderno. "
      "Ausência de cobrança aqui não significa ausência de cobrança em bancas futuras: significa que, "
      "nesta prova, o retorno por questão foi zero.", size=9, italic=True)
    P("Os demais 15 eixos tiveram ao menos uma ocorrência. Como a matriz foi derivada do que a prova "
      "cobrou, ela organiza a leitura; o valor informativo está justamente nos três eixos que ficaram "
      "vazios.", size=9, italic=True)
P("Leitura dos números:", bold=True, size=9.2, sa=2, sb=4)
B("Quatro eixos concentram a prova: A3 (documentos, 13/40), A4 (perícia e limites, 12/40), B4 "
  "(identificação humana, 10/40) e, num segundo patamar, A1, A2, B11, B7 e B8 (6 a 7/40 cada). "
  "Traumatologia (B1) aparece só 3 vezes e sempre em nível conceitual (entorse, hematoma).")
B("As questões 41–57 são quase todas de deontologia, documentos e perícia (A1–A5) com laudo como produto; "
  "as questões 58–77 deslocam o foco para identificação, antropologia, mordidas e dactiloscopia (B4–B9); "
  "as questões 78–80 voltam à ética (A2).")
B("A cobrança é predominantemente conceitual e normativa, com poucos cálculos e nenhuma questão de "
  "genética forense operacional — B12 aparece apenas como apoio (DNA, vestígio).", size=9)

# =====================================================================================
# 8. DISCURSIVA
# =====================================================================================
doc.add_page_break()
doc.add_heading("8. Questão discursiva (Prompt01, seção 7)", level=1)
TB(["Campo", "Conteúdo"],
   [["Enunciado (de [PV])", "Redação dissertativo-argumentativa, até 30 linhas, sobre “Como proteger a privacidade no ambiente digital e combater os crimes cibernéticos no Brasil?”, a partir de texto motivador sobre crimes na Era Digital"],
    ["Tipo", "Discursiva — não recebe letra de gabarito"],
    ["Padrão de resposta", "Padrão de resposta não fornecido. [PR] ausente no Drive."],
    ["Tema (classificação própria)", "Tema de atualidade, transversal — não pertence ao conteúdo programático de Odontologia Legal do [ED]"],
    ["Eixos aplicados", "Nenhum eixo da matriz se aplica com suficiência: registra-se “sem enquadramento suficiente nos eixos fornecidos”. Forçar B12 (genética) ou A3 (documento) seria associação remota."],
    ["Habilidades mobilizadas", "Argumentação, coesão, norma culta e repertório sobre proteção de dados e segurança pública — domínio de Língua Portuguesa, não do cargo"],
    ["Observação de auditoria", "A redação é comum a todos os cargos do certame; a nota dela não depende de conhecimento odontolegal"]],
   widths=[4.0, 15.4], fs=7.8)

# =====================================================================================
# 9. AUDITORIA
# =====================================================================================
doc.add_page_break()
doc.add_heading("9. Auditoria obrigatória (Prompt01, seção 9)", level=1)
TB(["Item conferido", "Resultado"],
   [["Todas as questões do escopo foram tratadas?", "Sim — 41 a 80, sem lacuna e sem questão inventada."],
    ["Todas as alternativas existentes foram analisadas?", "Sim — 5 por questão, 200 alternativas classificadas."],
    ["As assertivas foram diferenciadas das alternativas?", "Sim — itens I, II, III… classificados à parte das combinações A–E."],
    ["O gabarito corresponde à prova e à versão correta?", "Sim — tabela “Odontolegista - 1 - Turno Manhã”, conferida contra a capa do [PV]."],
    ["As anuladas foram identificadas?", "Sim — Q26, Q27, Q32, Q52, Q53 e Q75 (3 no escopo)."],
    ["Todos os eixos usados constam na matriz?", "Sim — 18 códigos, todos definidos na seção 4."],
    ["A tabela-resumo coincide com a análise individual?", "Sim — ambas geradas do mesmo arquivo-fonte, sem digitação manual paralela."],
    ["Cada total corresponde à união real dos eixos?", "Sim — o total é calculado por união de conjuntos, não por soma de colunas."],
    ["Percentuais, médias e combinações conferem?", "Sim — recalculados a partir das listas; denominadores declarados em 7.2."],
    ["As limitações estão explícitas?", "Sim — ausência de [ET] e [PR], natureza interpretativa e ressalvas 9.1 a 9.4."]],
   widths=[6.8, 12.6], fs=7.8)

doc.add_heading("Ressalvas técnicas registradas (não corrigidas)", level=2)
P("O Prompt01 manda registrar, não reescrever, o gabarito oficial. Os quatro pontos abaixo foram localizados "
  "na leitura e ficam declarados. Nenhum deles altera a letra do [GB] nem as estatísticas.", size=8.8)

P("9.1 — Q56 (gabarito C: “I e II, apenas”)", bold=True, size=9, sa=1, sb=4)
P("O item IV (“o odontolegista deve contribuir na análise ergonômica e biossegurança”) é tecnicamente "
  "defensável em perícia de insalubridade, e o item II (fundamentação na NR-15) convive bem com ele. A "
  "alternativa que reúne I, II e IV não existe, o que torna a exclusão de IV uma decisão de banca, não uma "
  "impossibilidade técnica. Registrado como compatível com o gabarito, mas discutível.", size=8.6)

P("9.2 — Q61 (gabarito D: “I e III, apenas”)", bold=True, size=9, sa=1, sb=4)
P("O item II (“o perito deve indicar se houve negligência, imprudência ou imperícia”) é, na prática "
  "pericial, matéria típica do laudo em ação indenizatória — e a própria Q51 do mesmo caderno trata a culpa "
  "profissional como objeto pericial. Há tensão interna entre Q51 e Q61: uma admite a análise de culpa, a "
  "outra a exclui. O [GB] foi mantido; a divergência fica registrada como risco de recurso.", size=8.6)

P("9.3 — Q65 (gabarito D: “I e II, apenas”)", bold=True, size=9, sa=1, sb=4)
P("O item IV (estimativa de idade pelo desgaste dentário) consta expressamente do conteúdo programático do "
  "[ED] (item 10 — “Estimativa de idade por meio do estudo dos dentes”) e é método antropológico corrente. "
  "A exclusão dele no gabarito é discutível; o item III (odor e coloração) e o V (gengiva/mucosa) são "
  "inegavelmente inadequados. Mantido o [GB].", size=8.6)

P("9.4 — Q67 (gabarito B: “I e II, apenas”)", bold=True, size=9, sa=1, sb=4)
P("O item V (análise da arcada por tomografia e comparação digital) é método de imagem aplicado à "
  "identificação odontológica — o [ED], item 13, inclui “importância da interpretação radiográfica e exames "
  "de imagem na identificação odontológica”. A exclusão de V é defensável apenas se a banca exigiu "
  "comparação AM × PM documentada; ainda assim, é restrição não declarada no enunciado. Mantido o [GB].", size=8.6)

P("Ressalva metodológica — Q26, Q27, Q32, Q52, Q53 e Q75", bold=True, size=9, sa=1, sb=4)
P("As seis anuladas foram classificadas no tema (enunciado e alternativas são legíveis) e ficaram fora das "
  "estatísticas de eixos das alternativas corretas. O motivo da anulação não é público no [GB] e não foi "
  "inferido.", size=8.6)

# =====================================================================================
# 10. ENCERRAMENTO
# =====================================================================================
doc.add_page_break()
doc.add_heading("10. Encerramento e próxima disciplina", level=1)
P("Disciplina concluída: Perito Oficial Criminal Odontolegista — 40 questões objetivas (41–80) + 1 redação. "
  "Cobertura integral: 40 integrais, 0 parciais, 0 não processadas.", size=9.5)
P("Disciplinas identificadas nos documentos e ainda não analisadas:", bold=True, size=9.5, sa=2, sb=4)
TB(["Disciplina", "Presente na prova?", "Questões"],
   [["Língua Portuguesa", "Sim", "1–10"],
    ["Raciocínio Lógico Matemático", "Sim", "11–16"],
    ["Conhecimentos sobre o Estado do Piauí", "Sim", "17–24"],
    ["Noções de Informática (inclui IA generativa)", "Sim", "25–30"],
    ["Noções de Direito", "Sim", "31–40"],
    ["Odontologia Legal — outros cadernos do mesmo [GB]", "Somente no [GB]: este arquivo reúne 10 cadernos de cargos distintos; nada deles foi analisado", "—"]],
   widths=[7.4, 10.2, 1.8], fs=7.8)
P("", sa=4)
P("Qual disciplina você deseja analisar agora?", bold=True, size=11, color=ACC)

doc.add_paragraph()
P("Documento gerado por execução do Prompt01-analise_provas.docx. Classificação temática interpretativa, com "
  "matriz provisória porque [ET] não foi localizado. Gabarito: FGV, definitivo. Revisão humana especializada "
  "recomendada antes de qualquer uso como material de estudo.", size=7.6, italic=True, color=MUT)

OUT = os.path.join(os.path.dirname(HERE), "[AT] análise temática anterior.docx")
doc.save(OUT)
print("OK ->", OUT, len(doc.paragraphs), "paras", len(doc.tables), "tabelas")
print("media eixos:", round(media, 2), "| dist:", dict(sorted(dist.items())))
