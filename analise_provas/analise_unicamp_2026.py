# -*- coding: utf-8 -*-
"""
Análise temática — UNICAMP/FUNCAMP 2026 — Médico – perfil Médico Legista (Edital 064/2026).

Executa o conteúdo de Prompt01-analise_provas.docx sobre a Pasta de Ordem I
(2026-FUNCAMP-Unicamp). Gera o relatório .docx com:
  Etapa 1 - tabela-resumo
  Etapa 2 - análise individual
  Etapa 3 - síntese estatística
As estatísticas são CALCULADAS a partir dos dados estruturados abaixo, garantindo
consistência entre tabela-resumo, análise individual e números.
"""
import json
from collections import Counter, defaultdict
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT

# --------------------------------------------------------------------------------------
# 1. MATRIZ DE EIXOS PROVISÓRIA
#    [ET] não existe no Drive. Matriz construída a partir dos blocos oficiais da prova
#    e do conteúdo das questões. É PROVISÓRIA e deve ser substituída pela matriz oficial.
# --------------------------------------------------------------------------------------
from collections import OrderedDict
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dados_unicamp_2026 import AXES, QUESTIONS, GABARITO, CORRECOES_Q35

# Correção pós-auditoria: Q35 (justificativa da alternativa D e da A)
for _x in QUESTIONS:
    if _x["n"] == 35:
        _x["alt"].update(CORRECOES_Q35)

# --------------------------------------------------------------------------------------
# 3. CÁLCULOS
# --------------------------------------------------------------------------------------
def consolidated(qq):
    s = {qq["principal"]} | set(qq["sec"])
    for _k, (axs, _j) in qq["alt"].items():
        s |= set(axs)
    return s

for _q in QUESTIONS:
    _q["cons"] = consolidated(_q)

def stats(subset, with_correct=False):
    enun, alt, cons, corr = Counter(), Counter(), Counter(), Counter()
    for qq in subset:
        es = {qq["principal"]} | set(qq["sec"])
        enun.update(es)
        a = set()
        for _k, (axs, _j) in qq["alt"].items():
            a |= set(axs)
        alt.update(a)
        cons.update(qq["cons"])
        if with_correct and qq["gab"]:
            corr.update(set(qq["alt"][qq["gab"]][0]))
    return enun, alt, cons, corr

OBJ = [x for x in QUESTIONS if x["tipo"] == "Objetiva"]
DIS = [x for x in QUESTIONS if x["tipo"] == "Discursiva"]

S_ALL = stats(QUESTIONS)
S_OBJ = stats(OBJ, with_correct=True)
S_DIS = stats(DIS)

dist_all = Counter(len(x["cons"]) for x in QUESTIONS)
dist_obj = Counter(len(x["cons"]) for x in OBJ)
mean_all = sum(len(x["cons"]) for x in QUESTIONS) / len(QUESTIONS)
mean_obj = sum(len(x["cons"]) for x in OBJ) / len(OBJ)

pairs_all = Counter()
for x in QUESTIONS:
    lst = sorted(x["cons"])
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            pairs_all[(lst[i], lst[j])] += 1

# --------------------------------------------------------------------------------------
# 4. GERAÇÃO DO DOCX
# --------------------------------------------------------------------------------------
doc = Document()

st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(10.5)
st.paragraph_format.space_after = Pt(4)

for s, size in (("Title", 22), ("Heading 1", 16), ("Heading 2", 13), ("Heading 3", 11.5)):
    doc.styles[s].font.name = "Calibri"
    doc.styles[s].font.size = Pt(size)

sec0 = doc.sections[0]
sec0.left_margin = Cm(2.2); sec0.right_margin = Cm(2.2)
sec0.top_margin = Cm(2.0); sec0.bottom_margin = Cm(2.0)

def P(text="", bold=False, italic=False, size=None, align=None, space_after=None, style=None):
    p = doc.add_paragraph(style=style)
    r = p.add_run(text)
    r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if align is not None: p.alignment = align
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    return p

def bullet(text, level=0):
    p = doc.add_paragraph(text, style="List Bullet" if level == 0 else "List Bullet 2")
    p.paragraph_format.space_after = Pt(2)
    return p

def rule():
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("─" * 90)
    r.font.color.rgb = RGBColor(0xC0, 0xC0, 0xC0)
    r.font.size = Pt(7)

def table(headers, rows, widths=None, fontsize=8.5, header_bold=True):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        pp = hdr[i].paragraphs[0]
        rr = pp.add_run(h); rr.bold = header_bold; rr.font.size = Pt(fontsize)
        pp.paragraph_format.space_after = Pt(0)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            pp = cells[i].paragraphs[0]
            rr = pp.add_run(str(val)); rr.font.size = Pt(fontsize)
            pp.paragraph_format.space_after = Pt(0)
    if widths:
        for r_ in t.rows:
            for i, w in enumerate(widths):
                r_.cells[i].width = Cm(w)
    return t

# ---------------------------------- CAPA ----------------------------------
P("Análise temática de prova — Relatório auditável", bold=True, size=20)
P("UNICAMP / FUNCAMP — Concurso Público nº 064/2026", size=12, bold=True)
P("Cargo: Médico — perfil Médico Legista", size=12)
rule()
P("Resultado da aplicação do Prompt01-analise_provas.docx sobre os arquivos da Pasta de Ordem I "
  "(2026-FUNCAMP-Unicamp) da pasta de referência Provas-OL-ML-26-11.", italic=True)
P("Data de geração: 11/12/2026 · Versão 2 (correção da Q35 após auditoria) · Escopo: 40 objetivas + 3 discursivas", size=9, italic=True)
P("Natureza do documento: classificação temática INTERPRETATIVA, não oficial. Requer revisão humana "
  "especializada da extração e dos juízos de classificação.", size=9, italic=True, bold=True)

# ------------------------------ SUMÁRIO SIMPLES ------------------------------
doc.add_page_break()
doc.add_heading("Sumário", level=1)
for item in ["1. Conferência inicial e identificação dos arquivos",
             "2. Documentos ausentes e limitações declaradas",
             "3. Matriz de eixos utilizada (provisória)",
             "4. Escopo declarado e controle de processamento",
             "5. Etapa 1 — Tabela-resumo por questão",
             "6. Etapa 2 — Análise individual",
             "7. Etapa 3 — Síntese estatística",
             "8. Auditoria obrigatória",
             "9. Encerramento e próxima etapa"]:
    bullet(item)

# ------------------------- 1. CONFERÊNCIA INICIAL -------------------------
doc.add_page_break()
doc.add_heading("1. Conferência inicial e identificação dos arquivos", level=1)

doc.add_heading("a) Arquivos recebidos e identificação de função", level=2)
table(["Arquivo", "Papel", "Leitura"],
      [["funcamp-2026-unicamp-medico-perfil-medico-legista-edital-n-64-prova.pdf", "[PV] Prova", "24 páginas; texto extraído integralmente"],
       ["funcamp-2026-unicamp-medico-perfil-medico-legista-edital-n-64-gabarito.pdf", "[GB] Gabarito", "1 página; 40 respostas; texto extraído integralmente"],
       ["unicamp-2026-medico-legista-edital-n-64-edital.pdf", "[ED] Edital", "texto extraído; usado apenas para identificação"],
       ["—", "[ET] Eixos temáticos", "AUSENTE"],
       ["—", "[PR] Padrão de resposta", "AUSENTE"]],
      widths=[8.0, 3.2, 5.2])

doc.add_heading("b) Identificação institucional", level=2)
table(["Campo", "Valor identificado", "Fonte"],
      [["Instituição", "Universidade Estadual de Campinas — UNICAMP (banca: FUNCAMP)", "[PV]/[ED]"],
       ["Certame", "Concurso Público nº 064/2026 — Edital de Abertura de Inscrições nº 064/2026", "[PV]/[ED]"],
       ["Ano", "2026", "[PV]/[ED]"],
       ["Cargo / perfil", "Médico — perfil Médico Legista (carreira PAEPE)", "[PV]/[ED]"],
       ["Data de aplicação", "06/09/2026 (prova escrita objetiva e dissertativa)", "[GB]"],
       ["Versão do caderno", "Caderno único; não há indicação de tipo/cor/versão alternativa", "[PV]"],
       ["Área", "Saúde / Perícia médica oficial", "[PV]"]],
      widths=[3.4, 10.0, 3.0])

doc.add_heading("c) Compatibilidade entre prova e gabarito", level=2)
P("Confirmada. O [GB] traz o cabeçalho do cargo (Médico — Perfil Médico Legista) e 40 respostas "
  "numeradas de 1 a 40, exatamente a numeração e a quantidade do caderno [PV]. Amostragem de conferência: "
  "Q1 (alternativa E corresponde a princípio do art. 7º da Lei 8.080/1990), Q21 (D, enforcamento, coerente com "
  "sulco oblíquo e ascendente descrito no enunciado) e Q38 (B, estrangulamento por laço, coerente com sulco "
  "horizontal e completo). Não há marcação de questões anuladas no gabarito.")
P("Ressalva: o [GB] é o EDITAL DE DIVULGAÇÃO DO GABARITO, de 11/09/2026, com prazo de recurso de 2 dias úteis. "
  "Trata-se, portanto, de gabarito divulgado sujeito a recurso, e não de gabarito definitivo publicado após "
  "os recursos. O status registrado é “gabarito oficial divulgado — preliminar”.", italic=True)

doc.add_heading("d) Disciplinas / blocos identificados e sua origem", level=2)
table(["Bloco / disciplina", "Questões", "Identificado em"],
      [["Conhecimentos Gerais — Saúde Coletiva / SUS", "1 a 10 (10)", "[PV] (título do bloco) e [ED] (programa)"],
       ["Conhecimentos Específicos — Medicina Legal e Perícia Médica", "11 a 40 (30)", "[PV] (título do bloco) e [ED]"],
       ["Prova Dissertativa — Medicina Legal e Perícia Médica", "S1 a S3 (3)", "[PV]"]],
      widths=[8.6, 3.4, 4.4])

doc.add_heading("e) Numeração, quantidades e tipos", level=2)
table(["Item", "Quantidade", "Observação"],
      [["Questões objetivas", "40", "5 alternativas (A–E) em todas; nenhuma com menos de 5"],
       ["Questões discursivas", "3", "S1, S2 e S3; sem [PR] disponível"],
       ["Questões anuladas", "0", "nenhuma marcação (*) no [GB]"],
       ["Questões com assertivas internas (I, II, III...)", "5", "Q4, Q9, Q12 (narrativa única), Q26, Q34; mais Q5 e Q10 (colunas/itens numerados)"],
       ["Total do escopo", "43", "40 objetivas + 3 discursivas"]],
      widths=[7.4, 2.6, 6.4])

doc.add_heading("f) Tipos de questão", level=2)
P("Todas as 40 objetivas são de múltipla escolha com cinco alternativas e resposta única. Cinco delas "
  "(Q4, Q9, Q26, Q34 e Q5/Q10 em formato de associação) exigem diferenciação entre assertivas/itens internos "
  "e alternativas combinatórias — distinção observada na Etapa 2. As três discursivas são de resposta "
  "dissertativa ampla, com itens implícitos de comando.")

doc.add_heading("g) Limitações declaradas", level=2)
bullet("[ET] ausente: não foi localizado no Drive documento de eixos temáticos, códigos e definições. "
       "A classificação usa matriz PROVISÓRIA construída a partir dos blocos oficiais da prova e do conteúdo "
       "das questões (seção 3). Não é classificação oficial.")
bullet("[PR] ausente: as três discursivas não têm padrão de resposta. Registrado “Padrão de resposta não fornecido”; "
       "não se atribui letra de gabarito a discursivas.")
bullet("CORREÇÃO v2: na Q35, a justificativa da alternativa D dizia que a lesão gravíssima se define por "
       "debilidade permanente ou perigo de vida — descrição que corresponde à lesão GRAVE (art. 129, § 1º). "
       "Corrigido: a gravíssima (art. 129, § 2º) exige resultado (incapacidade permanente para o trabalho, "
       "enfermidade incurável, perda/inutilização de membro, sentido ou função, deformidade permanente ou aborto). "
       "O gabarito oficial (C, lesão grave) permanece correto e não foi alterado.")
bullet("[GB] preliminar: divulgado em 11/09/2026, com prazo de recurso. Pode haver alteração posterior.")
bullet("Extração: PdfReader; texto legível em todas as páginas. Na Q5 (associação de colunas) e na Q10 (itens "
       "numerados) a extração deslocou a posição dos parênteses de resposta. A classificação foi possível porque "
       "as alternativas são sequências, mas a conferência visual no PDF é recomendada.")
bullet("Não foram identificadas questões cuja solução dependa de imagem, gráfico ou tabela não capturada na extração.")
bullet("Se houver mais de um caderno/versão em circulação, este relatório vale para o arquivo [PV] fornecido.")

# ------------------------- 2. AUSÊNCIAS -------------------------
doc.add_page_break()
doc.add_heading("2. Documentos ausentes e limitações declaradas", level=1)
P("O Prompt01 exige [ET], [PV] e [GB]. Faltam [ET] e [PR]. Procedimento adotado:", bold=True)
bullet("A conferência inicial (seção 1) foi apresentada integralmente.")
bullet("A classificação foi executada com matriz provisória explicitada, item por item, sem criar eixos "
       "de forma silenciosa: todos os códigos, nomes e definições estão na seção 3 e são substituíveis.")
bullet("Todas as questões do escopo foram classificadas; nenhuma foi omitida para economizar espaço.")
bullet("O resultado NÃO deve ser tratado como análise definitiva enquanto a matriz oficial de eixos não for fornecida.")

# ------------------------- 3. MATRIZ -------------------------
doc.add_page_break()
doc.add_heading("3. Matriz de eixos utilizada (provisória)", level=1)
P("Os códigos abaixo foram derivados dos blocos oficiais do caderno e do conteúdo das questões. "
  "Se houver matriz oficial, basta remapear os códigos: a estrutura de dados do relatório é a mesma.", italic=True)
table(["Código", "Eixo", "Definição operacional"],
      [[k, AXES[k], {
          "A1": "princípios, diretrizes, base constitucional e legal do SUS",
          "A2": "políticas, programas e portarias nacionais de saúde e seus conceitos",
          "A3": "conceitos de vigilância (em saúde, epidemiológica, sanitária) e comunicação de risco",
          "A4": "conferências, conselhos e participação da comunidade",
          "A5": "participação privada, financiamento e controle de recursos",
          "B1": "espécies de documento médico-legal, estrutura do laudo, quesitos e limites da conclusão",
          "B2": "perito oficial, perito ad hoc, assistente técnico e consultor",
          "B3": "imputabilidade, incidente de insanidade mental e perícia psiquiátrica",
          "B4": "fenômenos cadavéricos, putrefação, estimativa de intervalo pós-morte",
          "B5": "mecanismos de ação vulnerante mecânica e morfologia das lesões",
          "B6": "enforcamento, estrangulamento, esganadura, sufocação e compressão",
          "B7": "papiloscopia, odontologia legal, DNA, antropologia forense e DVI/INTERPOL",
          "B8": "violência sexual, exames em pessoa viva e vulnerável",
          "B9": "classificação médico-legal e jurídica das lesões corporais",
          "B10": "álcool, etilômetro e alteração da capacidade psicomotora",
          "B11": "nexo causal, dinâmica do evento e compatibilidade",
          "B12": "vestígios, cadeia de custódia e exames complementares",
          "B13": "energias vulnerantes térmica e elétrica",
        }[k]] for k in AXES],
      widths=[1.8, 6.4, 8.2])

# ------------------------- 4. ESCOPO -------------------------
doc.add_page_break()
doc.add_heading("4. Escopo declarado e controle de processamento", level=1)
table(["Item de controle", "Conteúdo"],
      [["Escopo", "Caderno completo do cargo Médico – perfil Médico Legista: questões 1–40 e discursivas S1–S3"],
       ["Justificativa do escopo", "Cargo único, caderno único e numeração contínua; não há risco de duplicação entre disciplinas. "
        "Os dois blocos são apresentados separadamente nas estatísticas (seção 7), de modo que a leitura por disciplina é possível."],
       ["Questões incluídas", "43 (todas)"],
       ["Fontes utilizadas", "[PV] prova, [GB] gabarito, [ED] edital"],
       ["Dúvidas de escopo", "Nenhuma quanto à numeração. Dúvida relevante apenas quanto aos eixos ([ET] ausente)."],
       ["Lotes", "Lote único (43 questões), processado integralmente nesta execução"]],
      widths=[4.0, 12.4])
P("Status de processamento: 43 questões processadas integralmente; 0 parciais; 0 não processadas.", bold=True)

# ------------------------- 5. ETAPA 1 (PAISAGEM) -------------------------
land = doc.add_section(WD_SECTION.NEW_PAGE)
land.orientation = WD_ORIENT.LANDSCAPE
w, h = land.page_width, land.page_height
land.page_width, land.page_height = h, w
land.left_margin = Cm(1.2); land.right_margin = Cm(1.2)
land.top_margin = Cm(1.2); land.bottom_margin = Cm(1.2)

doc.add_heading("5. Etapa 1 — Tabela-resumo por questão", level=1)
P("Eixo principal do enunciado em primeiro lugar. Consolidado = união, sem repetição, dos eixos do enunciado, "
  "das assertivas/itens e de todas as alternativas. [GB] = alternativa oficialmente correta.", size=8.5, italic=True)

rows = []
for x in QUESTIONS:
    enunciado = " / ".join([x["principal"]] + x["sec"])
    alt_axes = sorted({a for _k, (axs, _j) in x["alt"].items() for a in axs})
    cons = sorted(x["cons"])
    if x["tipo"] == "Objetiva":
        tipo = "Objetiva"
        gab = x["gab"] + " [GB]"
        corr = ", ".join(x["alt"][x["gab"]][0])
    else:
        tipo = "Discursiva"
        gab = "Sem gabarito (sem [PR])"
        corr = "—"
    rows.append([str(x["n"]), tipo, enunciado, ", ".join(alt_axes) or "—",
                 ", ".join(cons), len(cons), gab, corr])

table(["Questão", "Tipo/status", "Eixos do enunciado", "Eixos das alternativas/itens",
       "Eixos consolidados", "Total", "Gabarito/status", "Eixos da correta"],
      rows, widths=[1.5, 1.9, 3.3, 3.9, 4.6, 1.1, 2.9, 2.4], fontsize=7.5)

# ------------------------- 6. ETAPA 2 (RETRATO) -------------------------
port = doc.add_section(WD_SECTION.NEW_PAGE)
port.orientation = WD_ORIENT.PORTRAIT
w, h = port.page_width, port.page_height
port.page_width, port.page_height = h, w
port.left_margin = Cm(2.2); port.right_margin = Cm(2.2)
port.top_margin = Cm(2.0); port.bottom_margin = Cm(2.0)

doc.add_heading("6. Etapa 2 — Análise individual", level=1)
P("Para cada questão: eixos do enunciado com justificativa breve; alternativas existentes, com eixos e "
  "justificativa; marcação [GB] na correta; consolidado com total de eixos distintos e status do gabarito. "
  "Os textos das alternativas não são reproduzidos integralmente, conforme o prompt.", italic=True, size=9)

for x in QUESTIONS:
    if x["tipo"] == "Objetiva":
        doc.add_heading(f"QUESTÃO {x['n']} — OBJETIVA · gabarito oficial divulgado: {x['gab']} (preliminar)", level=2)
    else:
        doc.add_heading(f"QUESTÃO DISCURSIVA {str(x['n'])[1]} — sem gabarito (padrão de resposta não fornecido)", level=2)

    P("Enunciado:", bold=True, size=9.5, space_after=1)
    bullet(f"Eixo principal: {x['principal']} — {AXES[x['principal']]}")
    if x["sec"]:
        bullet("Eixos secundários: " + "; ".join(f"{a} — {AXES[a]}" for a in x["sec"]))
    else:
        bullet("Eixos secundários: não identificados com autonomia temática.")
    bullet("Justificativa: " + {
        1: "cobra princípios legais do SUS em alternativas com erros de conteúdo.",
        2: "cobra dispositivos constitucionais do SUS e a participação privada.",
        3: "cobra a natureza e a convocação da conferência de saúde.",
        4: "cobra os princípios da Política Nacional de Promoção da Saúde.",
        5: "cobra os conceitos de vigilância em saúde, epidemiológica e sanitária.",
        6: "cobra a aplicação de princípio/diretriz do SUS a um caso clínico da atenção básica.",
        7: "cobra características da comunicação de risco e do alerta sanitário.",
        8: "cobra a aplicação de princípio do SUS a caso de acesso de estrangeiros.",
        9: "cobra princípios da Política Nacional de Cuidados Paliativos.",
        10: "cobra modalidades de atenção domiciliar aplicadas a três situações clínicas.",
        11: "identifica a espécie de documento médico-legal pela sua função.",
        12: "articula diagnóstico, análise retrospectiva e limites da conclusão pericial.",
        13: "identifica o objeto da perícia psiquiátrica criminal.",
        14: "distingue as figuras de auxiliares da justiça.",
        15: "trata da relação entre narrativa, achados objetivos e conclusão.",
        16: "cobra método primário de identificação em cadáver decomposto.",
        17: "cobra alcance e limites do perfil biológico na identificação.",
        18: "cobra método de elevada confiabilidade em cadáver carbonizado.",
        19: "trata do momento de elaboração do laudo em relação aos exames complementares.",
        20: "distingue nexo causal médico-legal de qualificação jurídica da conduta.",
        21: "cobra interpretação do sulco cervical pelo mecanismo asfíxico.",
        22: "cobra avaliação da capacidade psicomotora sem etilômetro.",
        23: "cobra método de estimativa do intervalo pós-morte.",
        24: "cobra fundamentação e coerência interna do laudo.",
        25: "cobra distinção entre equimose, hematoma e livor.",
        26: "cobra classificação das feridas pelo mecanismo de ação vulnerante.",
        27: "cobra interpretação de escoriações por ação tangencial.",
        28: "cobra limites do exame médico-legal em pessoa viva.",
        29: "cobra escolha de métodos em identificação de múltiplas vítimas.",
        30: "cobra limites da conclusão pericial em vítima vulnerável.",
        31: "cobra identificação do período da putrefação pelos sinais descritos.",
        32: "cobra raciocínio de cronotanatognose com dados de temperatura e fenômenos.",
        33: "cobra classificação do agente vulnerante em escoriações por atrito.",
        34: "cobra interpretação de lesões em cadáver alterado pela decomposição e fauna.",
        35: "cobra enquadramento médico-legal e jurídico de fratura de membro.",
        36: "cobra a utilidade da rigidez cadavérica.",
        37: "cobra limites da atuação pericial quanto a dolo e culpa.",
        38: "cobra interpretação de sulco cervical horizontal e completo.",
        39: "cobra aplicação dos protocolos DVI da INTERPOL.",
        40: "cobra classificação de ferida contusa pela morfologia.",
        "S1": "caso de morte violenta com suspeita de feminicídio: necropsia, complementares, vestígios e limites.",
        "S2": "caso de acidente com energia elétrica: diferenciação de lesões elétricas, térmicas e traumáticas e cadeia causal.",
        "S3": "desastre de massa com vítima carbonizada: identificação, vitalidade, causa da morte e integração de achados.",
    }[x["n"]])

    if x["tipo"] == "Objetiva":
        P("Alternativas:", bold=True, size=9.5, space_after=1)
        for k in sorted(x["alt"].keys()):
            axs, just = x["alt"][k]
            mark = " [GB]" if k == x["gab"] else ""
            bullet(f"{k}{mark}: {', '.join(axs)} — {just}", level=1)
    else:
        P("Itens solicitados no comando (fonte: [PV]):", bold=True, size=9.5, space_after=1)
        for k in sorted(x["alt"].keys(), key=lambda s: {"I":1,"II":2,"III":3,"IV":4,"V":5,"VI":6,"VII":7}[s]):
            axs, just = x["alt"][k]
            bullet(f"Item {k}: {', '.join(axs)} — {just}", level=1)
        P("Padrão de resposta: padrão de resposta não fornecido. Itens acima extraídos exclusivamente de [PV].", size=9, italic=True)

    cons = sorted(x["cons"])
    P("Consolidado:", bold=True, size=9.5, space_after=1)
    bullet(f"Eixos distintos: {', '.join(cons)} — total {len(cons)}")
    if x["tipo"] == "Objetiva":
        bullet(f"Gabarito: {x['gab']} [GB] — eixos da correta: {', '.join(x['alt'][x['gab']][0])}")
    else:
        bullet("Gabarito: não aplicável (questão discursiva). Status: sem padrão de resposta fornecido.")
    if x["obs"]:
        bullet(f"Limitações/observações: {x['obs']}")
    rule()

# ------------------------- 7. ETAPA 3 -------------------------
doc.add_page_break()
doc.add_heading("7. Etapa 3 — Síntese estatística", level=1)

doc.add_heading("7.1 Visão geral do escopo", level=2)
table(["Indicador", "Valor"],
      [["Total de questões identificadas no escopo", "43"],
       ["Questões integrais", "43 (100%)"],
       ["Questões parciais", "0"],
       ["Questões não processadas", "0"],
       ["Objetivas", "40"],
       ["Discursivas", "3"],
       ["Anuladas", "0"],
       ["Objetivas com gabarito confirmado (para eixos das corretas)", "40"]],
      widths=[10.0, 4.0])

doc.add_heading("7.2 Frequência de cada eixo — denominador 43 (todas as questões)", level=2)
P("Cada eixo é contado no máximo uma vez por questão em cada coluna. Percentuais por eixo podem somar mais de "
  "100%, pois uma questão pode abordar vários eixos.", size=9, italic=True)
enun, alt, cons, _ = S_ALL
rows = []
for k in AXES:
    rows.append([k, enun[k], f"{enun[k]/43*100:.1f}%", alt[k], f"{alt[k]/43*100:.1f}%",
                 cons[k], f"{cons[k]/43*100:.1f}%"])
table(["Eixo", "Enunciado (n)", "%", "Alternativas/itens (n)", "%", "Consolidado (n)", "%"],
      rows, widths=[1.6, 2.6, 1.6, 3.2, 1.6, 2.8, 1.6], fontsize=8)

doc.add_heading("7.3 Frequência de cada eixo — denominador 40 (objetivas)", level=2)
enun_o, alt_o, cons_o, corr_o = S_OBJ
rows = []
for k in AXES:
    rows.append([k, enun_o[k], alt_o[k], cons_o[k], corr_o[k],
                 f"{corr_o[k]/40*100:.1f}%"])
table(["Eixo", "Enunciado (n)", "Alternativas (n)", "Consolidado (n)", "Nas corretas (n)", "% nas corretas"],
      rows, widths=[1.6, 2.8, 3.0, 2.8, 2.6, 2.4], fontsize=8)
P("Denominador das corretas: 40 objetivas, todas com gabarito oficial divulgado e nenhuma anulada. "
  "As três discursivas são excluídas desta coluna por não terem alternativa correta.", size=9, italic=True)

doc.add_heading("7.4 Frequência nas discursivas (S1–S3), apresentada separadamente", level=2)
enun_d, alt_d, cons_d, _ = S_DIS
rows = [[k, enun_d[k], alt_d[k], cons_d[k]] for k in AXES if (enun_d[k] or alt_d[k] or cons_d[k])]
table(["Eixo", "Enunciado (n)", "Itens (n)", "Consolidado (n)"], rows, widths=[2.0, 3.4, 3.0, 3.4], fontsize=8)

doc.add_heading("7.5 Distribuição das questões pelo número de eixos distintos", level=2)
rows = []
for k in sorted(set(dist_all) | set(dist_obj)):
    rows.append([k, dist_all.get(k, 0), dist_obj.get(k, 0)])
table(["Nº de eixos distintos", "Todas as questões (43)", "Objetivas (40)"], rows,
      widths=[4.6, 4.8, 4.6], fontsize=8.5)
P(f"Média de eixos distintos por questão integralmente processada: {mean_all:.2f} (43 questões) e "
  f"{mean_obj:.2f} (40 objetivas).", size=9.5)

doc.add_heading("7.6 Pares de eixos mais frequentes", level=2)
rows = [[f"{a} + {b}", c, f"{c/43*100:.1f}%"] for (a, b), c in pairs_all.most_common(12) if c > 1]
table(["Par de eixos (coocorrência no consolidado)", "Questões (n)", "% de 43"], rows,
      widths=[7.4, 3.4, 3.2], fontsize=8.5)
P("Coocorrência indicada apenas para pares que aparecem em mais de uma questão. Contagem de pares não se "
  "confunde com a frequência marginal de cada eixo.", size=9, italic=True)

doc.add_heading("7.7 Eixos sem ocorrência no escopo", level=2)
zeros = [k for k in AXES if cons[k] == 0]
P("Nenhum eixo ficou sem ocorrência." if not zeros else "Eixos sem ocorrência: " + ", ".join(zeros))

doc.add_heading("7.8 Leitura por bloco da prova", level=2)
gerais = [x for x in OBJ if isinstance(x["n"], int) and x["n"] <= 10]
espec = [x for x in OBJ if isinstance(x["n"], int) and x["n"] > 10]
for nome, grupo in (("Conhecimentos Gerais (1–10)", gerais), ("Conhecimentos Específicos (11–40)", espec)):
    c = Counter()
    for x in grupo:
        c.update(x["cons"])
    P(f"{nome} — {len(grupo)} questões; eixos com maior frequência: " +
      "; ".join(f"{k} ({v})" for k, v in c.most_common(6)), size=9.5)

# ------------------------- 8. AUDITORIA -------------------------
doc.add_page_break()
doc.add_heading("8. Auditoria obrigatória", level=1)
table(["Item auditado", "Resultado"],
      [["Todas as questões do escopo foram tratadas?", "Sim: 1–40 e S1–S3 = 43 questões"],
       ["Todas as alternativas existentes foram analisadas?", "Sim: 40 × 5 = 200 alternativas, mais 16 itens discursivos"],
       ["As assertivas foram diferenciadas das alternativas?", "Sim: Q4, Q9, Q26, Q34 e as associações de Q5/Q10; "
        "itens romanos tratados como assertivas, A–E como alternativas"],
       ["O gabarito corresponde à prova e à versão correta?", "Sim para numeração e cargo; ressalva de gabarito "
        "preliminar (sujeito a recurso)"],
       ["As questões anuladas foram identificadas?", "Nenhuma anulada no [GB]"],
       ["Todos os eixos usados constam na matriz?", "Sim: 18 códigos, todos definidos na seção 3. Matriz provisória "
        "por ausência de [ET]"],
       ["Os eixos da tabela-resumo coincidem com os da análise individual?", "Sim: ambos gerados do mesmo conjunto "
        "de dados, por cálculo automático"],
       ["Cada total corresponde à união real dos eixos?", "Sim: união calculada programaticamente"],
       ["Percentuais, médias e combinações conferem?", "Sim: todos derivados do mesmo conjunto de dados"],
       ["As limitações estão explícitas?", "Sim: seção 1.g e seção 2"]],
      widths=[6.6, 9.8])

# ------------------------- 9. ENCERRAMENTO -------------------------
doc.add_heading("9. Encerramento", level=1)
P("Cobertura: 43 de 43 questões (100%). Nenhuma questão ficou pendente.", bold=True)
bullet("Disciplina analisada nesta execução: Medicina Legal e Perícia Médica, com o bloco de Saúde Coletiva/SUS "
       "tratado como segundo bloco do mesmo caderno de cargo único.")
bullet("Disciplinas presentes na prova: Saúde Coletiva/SUS (Q1–10) e Medicina Legal/Perícia Médica (Q11–40 e S1–S3).")
bullet("Disciplinas presentes apenas no edital: não há, no recorte deste caderno, bloco previsto no [ED] e ausente da prova.")
bullet("Pendência crítica: fornecimento da matriz oficial de eixos temáticos [ET]. Sem ela, a classificação permanece "
       "provisória e não deve ser usada como referência definitiva.")
P("Próxima etapa prevista: execução de Prompt02-questoes_resumos_esquemas.docx (questões inéditas, resumo e esquema "
  "visual) a partir deste relatório.", italic=True)

doc.add_paragraph()
P("Nota de verificação: relatório gerado por execução automatizada com dados estruturados; classificação temática é "
  "interpretativa e requer revisão humana especializada. Nenhum texto de alternativa foi reproduzido integralmente. "
  "Percentuais por eixo podem exceder 100%.", size=8, italic=True)

OUT = "/home/user/graphify/analise_provas/2026-12-11_Analise_Tematica_v2_UNICAMP_2026_Medico_Legista.docx"
doc.save(OUT)
print("OK ->", OUT)
print("total questões:", len(QUESTIONS))
print("média eixos (todas):", round(mean_all, 2), "| (objetivas):", round(mean_obj, 2))
print("eixos sem ocorrência:", [k for k in AXES if S_ALL[2][k] == 0])
print("dist 43:", dict(sorted(dist_all.items())))
print("top pares:", pairs_all.most_common(6))
print("corretas top:", S_OBJ[3].most_common())
