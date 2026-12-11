# -*- coding: utf-8 -*-
"""
Execução do Prompt02-questoes_resumos_esquemas.docx
Disciplina: Medicina Legal / Odontologia Legal — UNICAMP/FUNCAMP 2026 (Pasta de Ordem I)
Produtos: MÓDULO A (resumo), MÓDULO B (4 questões inéditas, gabarito comentado) e
          MÓDULO C (5 esquemas visuais), a partir do [AT] análise temática v2.
"""
import os, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

INK = RGBColor(0x1B, 0x1B, 0x1B)
ACC = RGBColor(0x82, 0x1F, 0x1F)
MUT = RGBColor(0x55, 0x55, 0x55)

doc = Document()
st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(10.5)
st.paragraph_format.space_after = Pt(4)
for nm, sz in (("Title", 21), ("Heading 1", 15.5), ("Heading 2", 12.5), ("Heading 3", 11)):
    doc.styles[nm].font.name = "Calibri"
    doc.styles[nm].font.size = Pt(sz)
    doc.styles[nm].font.color.rgb = INK

sec = doc.sections[0]
sec.left_margin = sec.right_margin = Cm(2.2)
sec.top_margin = sec.bottom_margin = Cm(2.0)


def P(text="", bold=False, italic=False, size=None, color=None, align=None,
      sa=None, sb=None, style=None):
    p = doc.add_paragraph(style=style)
    r = p.add_run(text)
    r.bold, r.italic = bold, italic
    if size: r.font.size = Pt(size)
    if color is not None: r.font.color.rgb = color
    if align is not None: p.alignment = align
    if sa is not None: p.paragraph_format.space_after = Pt(sa)
    if sb is not None: p.paragraph_format.space_before = Pt(sb)
    return p


def B(text, level=0, bold=False):
    style = "List Bullet" if level == 0 else "List Bullet 2"
    p = doc.add_paragraph(style=style)
    r = p.add_run(text)
    r.bold = bold
    p.paragraph_format.space_after = Pt(2)
    return p


def RULE():
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("─" * 92)
    r.font.color.rgb = RGBColor(0xC8, 0xC8, 0xC8)
    r.font.size = Pt(7)


def _fix(t):
    """Desliga o autofit e fixa o layout, para o Word respeitar as larguras."""
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    t.autofit = False
    tblPr = t._tbl.tblPr
    for tag in ("tblLayout",):
        for el in tblPr.findall(qn("w:" + tag)):
            tblPr.remove(el)
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    tblPr.append(lay)


def TB(headers, rows, widths=None, fs=8.5, header_fill=True):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        rr = c.paragraphs[0].add_run(h)
        rr.bold = True
        rr.font.size = Pt(fs)
        c.paragraphs[0].paragraph_format.space_after = Pt(0)
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            rr = cells[i].paragraphs[0].add_run(str(v))
            rr.font.size = Pt(fs)
            cells[i].paragraphs[0].paragraph_format.space_after = Pt(0)
    if widths:
        for i, w in enumerate(widths):
            t.columns[i].width = Cm(w)
        for r_ in t.rows:
            for i, w in enumerate(widths):
                r_.cells[i].width = Cm(w)
    _fix(t)
    return t


def CALLOUT(title, lines, color=ACC):
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    c = t.rows[0].cells[0]
    t.columns[0].width = Cm(16.5)
    c.width = Cm(16.5)
    _fix(t)
    c.text = ""
    p = c.paragraphs[0]
    r = p.add_run(title)
    r.bold = True
    r.font.size = Pt(9.5)
    r.font.color.rgb = color
    p.paragraph_format.space_after = Pt(3)
    for ln in lines:
        pp = c.add_paragraph()
        rr = pp.add_run(ln)
        rr.font.size = Pt(9)
        pp.paragraph_format.space_after = Pt(2)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


# ======================================================================================
# CAPA
# ======================================================================================
P("Material de estudo — Medicina Legal e Odontologia Legal", bold=True, size=20)
P("Questões inéditas, resumo e esquemas visuais", size=13, bold=True, color=ACC)
RULE()
P("UNICAMP / FUNCAMP — Concurso Público nº 064/2026 · Cargo: Médico — perfil Médico Legista",
  size=10.5)
P("Produto da execução do Prompt02-questoes_resumos_esquemas.docx sobre a Pasta de Ordem I "
  "(2026-FUNCAMP-Unicamp) da pasta de referência Provas-OL-ML-26-11.", italic=True, size=9.5)
P("Fontes: [PV] prova, [GB] gabarito e [ED] edital da pasta I; [AT] análise temática v2 "
  "(2026-12-11_Analise_Tematica_v2_UNICAMP_2026_Medico_Legista.docx).", italic=True, size=9.5)
P("Data: 11/12/2026.", size=9.5)

CALLOUT("AVISO OBRIGATÓRIO",
        ["As questões deste documento são INÉDITAS, geradas para estudo. Não são questões da banca e não "
         "têm vínculo com a FUNCAMP, a UNICAMP ou qualquer instituição.",
         "Todo material e todo gabarito exigem revisão humana especializada. A classificação temática que "
         "orientou a seleção dos tópicos é interpretativa, não oficial.",
         "A matriz de eixos temáticos [ET] não foi localizada no Drive; o [AT] usa matriz provisória "
         "explicitada. O [GB] é a versão divulgada em 11/09/2026, sujeita a recurso."])

# ======================================================================================
# 1. CONFERÊNCIA INICIAL
# ======================================================================================
doc.add_page_break()
doc.add_heading("1. Conferência inicial das fontes", level=1)

doc.add_heading("1.1 Fontes utilizadas, papéis e versões", level=2)
TB(["Fonte", "Papel", "Arquivo / versão", "Situação"],
   [["[AT]", "Análise temática anterior", "2026-12-11_Analise_Tematica_v2_…docx (43 questões)", "Auditada; 1 correção aplicada na v2"],
    ["[PV]", "Prova", "funcamp-2026-unicamp-medico-perfil-medico-legista-edital-n-64-prova.pdf", "24 p.; texto legível"],
    ["[GB]", "Gabarito", "…-gabarito.pdf — divulgação de 11/09/2026", "Preliminar (sujeito a recurso)"],
    ["[ED]", "Edital", "unicamp-2026-medico-legista-edital-n-64-edital.pdf", "Usado para cargo e programa"],
    ["[ET]", "Eixos temáticos", "—", "AUSENTE no Drive"],
    ["[PR]", "Padrão de resposta", "—", "AUSENTE"]],
   widths=[1.6, 4.0, 7.4, 3.6], fs=8)

doc.add_heading("1.2 Divergência encontrada no [AT] e providência", level=2)
P("A conferência dos dados essenciais do [AT] contra [PV]/[GB], exigida pelo Prompt02 (seção 1), "
  "localizou um erro de justificativa, já corrigido e incorporado a este material:", size=10)
TB(["Item", "Como estava no [AT] v1", "Como deve ser", "Efeito"],
   [["Q35 — alternativa D",
     "Dizia que a lesão gravíssima se define por “debilidade permanente ou perigo de vida”.",
     "Essa descrição é a da lesão GRAVE (CP, art. 129, § 1º). A gravíssima (art. 129, § 2º) exige "
     "resultado: incapacidade permanente para o trabalho, enfermidade incurável, perda ou inutilização "
     "de membro, sentido ou função, deformidade permanente ou aborto.",
     "Gabarito oficial (C) permanece correto. Justificativa corrigida na v2; nenhuma estatística do [AT] "
     "foi afetada, porque a classificação de eixos não mudou."]],
   widths=[3.0, 3.8, 6.4, 3.4], fs=8)
P("Confirmados sem alteração: Q17 (B) e Q26 (A), ambas coerentes com o gabarito oficial e com o "
  "conteúdo do caderno. Registra-se também que a Q7 tem gabarito oficial D, com redação de item que "
  "se aproxima da definição de “alerta”, hipótese de recurso — mantida como está no [AT], por ser "
  "gabarito oficial.", size=9.5, italic=True)

doc.add_heading("1.3 Disciplinas: prova × edital", level=2)
TB(["Disciplina / bloco", "Na prova?", "No edital?", "Questões"],
   [["Saúde Coletiva / SUS", "Sim", "Sim", "1–10"],
    ["Medicina Legal e Perícia Médica", "Sim", "Sim", "11–40 e S1–S3"],
    ["Odontologia Legal", "Não neste caderno", "Previsto para o perfil Odontolegista", "—"]],
   widths=[6.0, 2.4, 5.4, 2.8], fs=8.5)

# ======================================================================================
# 2. PARÂMETROS
# ======================================================================================
doc.add_page_break()
doc.add_heading("2. Parâmetros do trabalho (confirmados pelo usuário)", level=1)
TB(["Parâmetro", "Definição", "Origem"],
   [["Disciplina", "Conhecimentos Específicos — Medicina Legal / Odontologia Legal (questões 11–40 e S1–S3)", "Usuário"],
    ["Público e objetivo", "Candidato ao cargo de Médico Legista; revisão dirigida por incidência temática", "Inferido do [AT]"],
    ["Produtos", "Resumo (Módulo A) + esquemas visuais (Módulo C) + questões (Módulo B)", "Usuário"],
    ["Questões", "4 objetivas A–E, nível intermediário, inéditas, com gabarito comentado", "Usuário"],
    ["Gabarito", "Em seção separada, ao final (seção 6)", "Usuário + Prompt02 §5"],
    ["Data de referência", "Legislação vigente até 2026; prova aplicada em 06/09/2026", "Prompt02 §3"],
    ["Eixos orientadores", "B1 (documento e limites), B5 (energias mecânicas), B4 (tanatologia), B7 (identificação), "
     "B8 (sexologia), B12 (vestígios) — os de maior peso no [AT]", "[AT] §7"]],
   widths=[3.4, 10.2, 3.0], fs=8.5)
P("Não foram feitas perguntas adicionais porque os parâmetros foram definidos de forma completa na "
  "solicitação (Prompt02, seção 1: “se o material já definir claramente os parâmetros, prossiga sem "
  "perguntas desnecessárias”).", size=9, italic=True)

# ======================================================================================
# 3. MÓDULO A — RESUMO
# ======================================================================================
doc.add_page_break()
doc.add_heading("3. MÓDULO A — Resumo da disciplina", level=1)

doc.add_heading("a) Objetivos de aprendizagem e delimitação", level=2)
B("Reconhecer, pela morfologia da lesão, o mecanismo de ação vulnerante e seus limites de conclusão.")
B("Estimar o intervalo pós-morte por análise integrada dos fenômenos cadavéricos.")
B("Distinguir métodos primários e secundários de identificação humana e o alcance de cada um.")
B("Delimitar o que o laudo pericial pode e não pode afirmar, separando competência técnica de competência jurídica.")
B("Aplicar o raciocínio de cadeia de custódia na coleta, preservação e encaminhamento de vestígios.")
P("Delimitação: cobre os eixos de maior incidência no [AT]. Não esgota perícia psiquiátrica, toxicologia "
  "analítica, genética forense laboratorial nem a parte processual penal. Fundamentação em [PV]/[GB] "
  "identifica o QUE foi cobrado; o conteúdo doutrinário e legal é indicado na seção 3.f.", size=9.5, italic=True)

doc.add_heading("b) Conceitos essenciais e relações", level=2)
TB(["Conceito", "Definição operacional para prova", "Liga-se a"],
   [["Energia vulnerante", "Agente que produz lesão: mecânica, física (térmica, elétrica), química, biológica.", "B5, B13"],
    ["Mecanismo × agente", "A morfologia revela o MECANISMO; a individualização do AGENTE depende do instrumento.", "B5"],
    ["Equimose", "Infiltração de sangue extravasado nos tecidos, por ruptura vascular — pele íntegra.", "B5"],
    ["Hematoma", "Coleção de sangue com aumento de volume; distingue-se da equimose pela palpação.", "B5"],
    ["Livores", "Fenômeno cadavérico por hipóstase; não é lesão traumática.", "B4"],
    ["Cronotanatognose", "Estimativa do intervalo pós-morte por fenômenos integrados, com margem.", "B4"],
    ["Perfil biológico", "Sexo, idade, estatura e afinidade populacional; TRIAGEM, não identidade.", "B7"],
    ["Método primário", "Papiloscopia, odontologia legal, DNA e características ósseas; individualizam.", "B7"],
    ["Cadeia de custódia", "Rastreabilidade do vestígio da coleta ao destino, com documentação de cada passo.", "B12"],
    ["Laudo", "Descrição + resposta a quesitos + conclusão técnico-científica do exame de corpo de delito.", "B1"],
    ["Perito ad hoc", "Designado para ato específico, por ausência de perito oficial.", "B2"],
    ["Nexo causal", "Relação entre evento e resultado, afirmada em termos de compatibilidade técnica.", "B11"]],
   widths=[3.4, 9.6, 3.6], fs=8)

doc.add_heading("c) Regras, etapas, classificações e exceções", level=2)
P("Classificação das lesões corporais (CP, art. 129) — regra e exceções:", bold=True, size=10, sa=2)
TB(["Categoria", "Critério", "Exemplo de prova"],
   [["Leve (caput)", "Residual: não incide nenhuma qualificadora.", "Q35 — alternativa A (distrator)"],
    ["Grave (§ 1º)", "Incapacidade para ocupações habituais por mais de 30 dias; perigo de vida; "
     "debilidade permanente de membro, sentido ou função; aceleração do parto.",
     "Q35 — fratura de rádio [GB] C"],
    ["Gravíssima (§ 2º)", "Incapacidade permanente para o trabalho; enfermidade incurável; perda ou "
     "inutilização de membro, sentido ou função; deformidade permanente; aborto.",
     "Q35 — alternativa D (distrator)"],
    ["Seguida de morte (§ 3º)", "Resultado morte, com nexo e ausência de animus necandi.", "Q35 — alternativa E (distrator)"]],
   widths=[3.2, 9.4, 4.0], fs=8)
P("Asfixiologia — regra de discriminação:", bold=True, size=10, sa=2, sb=6)
B("Sulco oblíquo e ascendente, interrompido no nó → enforcamento (Q21).")
B("Sulco horizontal e completo → estrangulamento por laço (Q38).")
B("Ausência de sulco de laço com sinais de ação manual → esganadura.")
P("Identificação humana — etapas: (1) preservar, numerar e documentar; (2) buscar dados ante mortem; "
  "(3) aplicar métodos primários disponíveis; (4) resultados concordantes fundamentam a identificação; "
  "(5) laudo com limites explícitos (Q39, S3).", size=10)
P("Limite pericial — regra constante: o perito responde o quê e como; dolo, culpa, tipificação, "
  "imputabilidade e autoria pertencem ao juízo (Q12, Q20, Q37).", size=10)
P("Exceção que virou questão: recusa ao etilômetro não impede a conclusão sobre capacidade psicomotora, "
  "que se faz pela avaliação conjunta de sinais clínicos e diagnóstico diferencial (Q22).", size=10)

doc.add_heading("d) Quadro comparativo, exemplos e alertas de confusão", level=2)
TB(["Par confundível", "Critério de separação", "Como a prova cobra"],
   [["Equimose × hematoma × livor", "Infiltração × coleção × fenômeno cadavérico", "Q25"],
    ["Cortante × cortocontundente", "Gume puro × gume com massa (fratura óssea associada)", "Q26, Q40"],
    ["Enforcamento × estrangulamento", "Sulco oblíquo/ascendente × horizontal/completo", "Q21, Q38"],
    ["Enfisematoso × cromático", "Produção gasosa × mancha verde abdominal", "Q31"],
    ["Perfil biológico × identificação", "Triagem × individualização positiva", "Q17, Q29"],
    ["Laudo × parecer × atestado", "Corpo de delito × opinião técnica × estado de saúde", "Q11"],
    ["Perito oficial × ad hoc × assistente", "Quadro permanente × ato específico × indicação pela parte", "Q14"]],
   widths=[4.6, 8.2, 3.8], fs=8)
P("Exemplo original curto (não é caso da prova): “vítima com ferida de bordas regulares, secção de planos "
  "profundos e fratura óssea cuja linha acompanha o trajeto” → sugere gume com massa, isto é, ação "
  "cortocontundente; sem o instrumento, conclui-se mecanismo, não agente.", size=9.5, italic=True)

doc.add_heading("e) Síntese para revisão rápida", level=2)
for t in ("Morfologia → mecanismo. Instrumento → agente. Sem instrumento, só compatibilidade.",
          "Sulco cervical decide a asfixia: oblíquo/ascendente = enforcamento; horizontal/completo = estrangulamento.",
          "IPM nunca por um só fenômeno: integrar fenômenos + ambiente + cadáver + circunstância.",
          "Identificação positiva exige método primário concordante e documentado.",
          "Perfil biológico exclui e restringe; não identifica.",
          "Perito diz O QUÊ e COMO. Juízo diz POR QUÊ juridicamente.",
          "Vestígio: documentar antes de coletar; acondicionar, lacrar, registrar e encaminhar."):
    B(t)

doc.add_heading("f) Referências por bloco", level=2)
TB(["Bloco do resumo", "Fonte de fundamentação", "Verificabilidade"],
   [["Lesões corporais", "Código Penal, art. 129, caput, §§ 1º, 2º e 3º", "Texto legal — conferível"],
    ["Documento pericial e peritos", "CPP, arts. 158 e 159, com a redação da Lei nº 13.964/2019", "Texto legal — conferível"],
    ["Cadeia de custódia", "CPP, arts. 158-A a 158-F (Lei nº 13.964/2019)", "Texto legal — conferível"],
    ["Cronotanatognose", "Doutrina médico-legal clássica; nomograma de Henssge para temperatura retal × "
     "ambiente × peso corporal, como método de ESTIMATIVA com margem", "Método; não se afirma valor exato"],
    ["Identificação e DVI", "Guia de Identificação de Vítimas de Desastres da INTERPOL (DVI Guide), "
     "princípio de comparação ante mortem × post mortem e de métodos primários", "Documento técnico"],
    ["Violência sexual", "Protocolo do Ministério da Saúde para atenção integral a pessoas em situação de "
     "violência sexual; CPP, art. 158", "Documento técnico + texto legal"],
    ["Mecanismos de lesão", "Doutrina de medicina legal (energias vulnerantes); confirmada pelo conteúdo de "
     "[PV] Q25, Q26, Q27, Q33, Q40", "Doutrina + [PV]"]],
   widths=[3.6, 9.2, 3.8], fs=8)
P("Não foram citados números de página, de artigos ou de decisões que não pudessem ser verificados. "
  "Onde a referência é doutrinária e sem edição fixada, isso está declarado como tal.", size=9, italic=True)

doc.add_heading("Separação entre fonte, inferência e exemplo", level=2)
B("FONTE: o que está em [PV]/[GB] (numeração, gabaritos) e em texto legal expresso.")
B("INFERÊNCIA: articulação entre doutrina e itens do caderno, sinalizada como interpretação.")
B("EXEMPLO ORIGINAL: caso curto criado para fixação, sempre marcado como original e não atribuído à banca.")

# ======================================================================================
# 4. MÓDULO B — QUESTÕES INÉDITAS
# ======================================================================================
doc.add_page_break()
doc.add_heading("4. MÓDULO B — Questões inéditas", level=1)
CALLOUT("NATUREZA DAS QUESTÕES",
        ["As 4 questões a seguir são INÉDITAS, geradas para estudo. Não são questões da banca FUNCAMP, "
         "não foram extraídas da prova e não reproduzem enunciado ou alternativa de [PV].",
         "Formato: múltipla escolha A–E, uma única resposta mais adequada, dificuldade intermediária.",
         "O gabarito comentado está em seção separada (seção 6), como solicitado."])

QUESTOES = [
    {
        "n": 1,
        "eixo": "B1 — Documentos médico-legais e limites técnicos da conclusão",
        "dif": "Intermediária",
        "enun": [
            "Durante uma perícia de morte violenta, a autoridade requisitante formula quesitos de duas "
            "naturezas: (i) qual foi a causa médica da morte e se há nexo entre as lesões e o evento "
            "investigado; (ii) se o investigado agiu com dolo e se era imputável ao tempo do fato.",
            "O perito conclui que possui elementos para responder integralmente ao primeiro grupo e "
            "nenhum elemento técnico para responder ao segundo.",
            "Nessa situação, a conduta técnico-legal correta é:",
        ],
        "alts": {
            "A": "responder aos dois grupos de quesitos, pois, uma vez formulados pela autoridade "
                 "requisitante, passam a integrar o objeto da perícia.",
            "B": "responder aos quesitos de natureza médica, registrando causa e nexo, e consignar "
                 "expressamente que a classificação jurídica da conduta e a imputabilidade não integram "
                 "o objeto da perícia.",
            "C": "devolver a requisição sem laudo, exigindo que a autoridade reformule os quesitos antes "
                 "de qualquer exame.",
            "D": "responder aos quesitos jurídicos com base nos achados objetivos, desde que a resposta "
                 "seja apresentada como hipótese e não como certeza.",
            "E": "elaborar o laudo apenas com a descrição dos achados, remetendo à autoridade a "
                 "formulação das conclusões médicas.",
        },
        "ok": "B",
        "just_ok": "O perito responde o que é de sua competência — causa médica, nexo e compatibilidade — "
                   "e delimita, de forma expressa, o que não é: dolo, culpa, tipificação e imputabilidade "
                   "são juízos jurídicos. A delimitação explícita é parte da qualidade técnica do laudo e "
                   "não uma recusa.",
        "just": {
            "A": "Confunde quesito formulado com competência para responder. A autoridade pode perguntar; "
                 "isso não desloca a fronteira técnico-jurídica.",
            "C": "Impede a perícia por um vício sanável. O correto é responder ao que cabe e delimitar o "
                 "restante, não interromper o exame.",
            "D": "Apresentar como hipótese não corrige o vício: a matéria continua fora da competência "
                 "pericial, e a roupagem de hipótese sugere apoio técnico inexistente.",
            "E": "A conclusão é parte essencial do laudo. Omiti-la transfere ao leigo uma tarefa técnica "
                 "que é do perito.",
        },
        "fonte": "[PV] Q12, Q20 e Q37; CPP, arts. 158 e 159 (redação da Lei nº 13.964/2019).",
    },
    {
        "n": 2,
        "eixo": "B5 — Energias vulnerantes mecânicas",
        "dif": "Intermediária",
        "enun": [
            "No exame de corpo de delito, o médico-legista descreve três lesões, sem dispor dos "
            "instrumentos:",
            "I. ferida linear de bordas regulares e nítidas, sem pontes de tecido entre as vertentes, com "
            "secção de músculo e de vaso, e ausência de fratura óssea subjacente;",
            "II. ferida de bordas irregulares, com escoriação e equimose das margens, pontes de tecido "
            "íntegro entre as vertentes e ausência de fratura óssea subjacente;",
            "III. múltiplas perdas superficiais de epiderme, paralelas entre si, em antebraço de vítima "
            "arrastada sobre superfície áspera.",
            "A associação correta entre cada lesão e o mecanismo de ação vulnerante é:",
        ],
        "alts": {
            "A": "I — cortante; II — contundente; III — contundente por atrito tangencial.",
            "B": "I — perfurante; II — cortocontundente; III — cortante.",
            "C": "I — cortocontundente; II — cortante; III — perfurante.",
            "D": "I — cortante; II — perfurocontundente; III — cortante.",
            "E": "I — perfurante; II — contundente; III — contundente por pressão.",
        },
        "ok": "A",
        "just_ok": "A lesão I tem os sinais do gume puro (bordas regulares e nítidas, sem pontes de tecido, "
                   "sem fratura), o que define ação cortante. A lesão II reúne bordas irregulares, "
                   "escoriação e equimose marginais e pontes de tecido íntegro, sinais da ação contundente. "
                   "A lesão III é a escoriação típica do atrito tangencial, modalidade da energia "
                   "contundente que permite inferir o sentido do deslizamento — não o objeto.",
        "just": {
            "B": "Perfurante produz solução puntiforme, sem gume; e a III não tem qualquer elemento de "
                 "corte, por não haver gume no arrastamento.",
            "C": "Inverte os mecanismos: a I não tem componente de massa (logo não é cortocontundente) e a "
                 "II não tem gume (logo não é cortante). Se a II trouxesse fratura óssea com traço "
                 "acompanhando o gume, aí sim se cogitaria ação cortocontundente.",
            "D": "Perfurocontundente pressupõe agente perfurante com massa (projétil, por exemplo); a II "
                 "mostra pontes de tecido íntegro, que são próprias da ferida contusa.",
            "E": "Confunde perfurante com cortante na I e troca atrito por pressão na III; a disposição "
                 "linear e paralela indica deslizamento, não compressão.",
        },
        "fonte": "[PV] Q26, Q27, Q33 e Q40; doutrina de energias vulnerantes mecânicas.",
    },
    {
        "n": 3,
        "eixo": "B4 — Tanatologia e cronotanatognose",
        "dif": "Intermediária",
        "enun": [
            "Cadáver de adulto é encontrado em residência fechada. Na necropsia: livores dorsais que não "
            "se modificam à digitopressão, rigidez generalizada, temperatura retal de 28 °C, temperatura "
            "ambiente de 18 °C e ausência de mancha verde abdominal. A investigação informa que a vítima "
            "foi vista com vida por um vizinho na noite anterior.",
            "Para estimar o intervalo pós-morte, a conduta técnico-legal correta é:",
        ],
        "alts": {
            "A": "calcular a média entre o tempo estimado pelo resfriamento e o tempo estimado pela "
                 "rigidez, adotando o resultado como intervalo.",
            "B": "fixar o intervalo em 8 a 24 horas, com base exclusiva na rigidez generalizada, por ser "
                 "o fenômeno de maior regularidade cronológica.",
            "C": "estimar por análise integrada dos fenômenos cadavéricos, das condições ambientais e das "
                 "características do cadáver, apresentando um intervalo e confrontando-o com os dados da "
                 "investigação.",
            "D": "aplicar o nomograma de Henssge e apresentar o valor obtido como intervalo exato, "
                 "dispensando os dados circunstanciais.",
            "E": "adotar o último avistamento com vida como marco inicial do intervalo e desconsiderar os "
                 "fenômenos cadavéricos, por serem influenciados pelo ambiente.",
        },
        "ok": "C",
        "just_ok": "A cronotanatognose é raciocínio integrado: fenômenos (resfriamento, rigidez, livores, "
                   "transformativos) + ambiente + características do cadáver, sempre com resultado em "
                   "intervalo e confronto com a investigação. Os achados do caso são coerentes com um "
                   "intervalo compatível com a noite anterior, mas a conclusão deve ser intervalar e "
                   "fundamentada.",
        "just": {
            "A": "Somar ou promediar estimativas independentes não tem base técnica: os fenômenos não são "
                 "medidas aditivas e o ambiente pesa de forma diferente em cada um.",
            "B": "Rigidez não é o fenômeno de maior regularidade; sofre influência de temperatura, massa "
                 "muscular e causa da morte. Isolá-la é erro de método.",
            "D": "O nomograma é ferramenta válida de estimativa, mas fornece intervalo com margem, e não "
                 "valor exato; dispensar dados circunstanciais contraria o próprio método.",
            "E": "O último avistamento é dado de investigação que deve ser confrontado, não convertido em "
                 "marco inicial certo, e não autoriza descartar os fenômenos.",
        },
        "fonte": "[PV] Q23, Q32 e Q36; doutrina de tanatologia e método de Henssge.",
    },
    {
        "n": 4,
        "eixo": "B7 — Identificação humana e vestígios",
        "dif": "Intermediária",
        "enun": [
            "Após desastre com múltiplas vítimas, chega ao instituto um corpo carbonizado, sem "
            "possibilidade de reconhecimento facial. Estão disponíveis: prontuário odontológico ante "
            "mortem de um passageiro desaparecido; impressões digitais parcialmente comprometidas pelo "
            "calor; e amostra de familiar em processamento para análise genética. Um parente apresenta "
            "documento de identidade encontrado próximo ao corpo e pede a liberação imediata.",
            "A conduta técnico-legal correta é:",
        ],
        "alts": {
            "A": "liberar o corpo ao parente, dado que o documento encontrado nas proximidades e o "
                 "reconhecimento familiar são suficientes para a entrega.",
            "B": "aguardar o resultado da análise genética antes de qualquer providência, por ser o único "
                 "método com valor de identificação positiva.",
            "C": "documentar o exame, comparar dados ante mortem e post mortem pelos métodos primários "
                 "disponíveis e fundamentar a identificação nos resultados concordantes, registrando os "
                 "limites de cada método.",
            "D": "considerar a identificação estabelecida pelas impressões digitais, ainda que "
                 "parcialmente comprometidas, por ser a papiloscopia o método de referência.",
            "E": "estabelecer a identificação positiva pelo perfil biológico (sexo, faixa etária, estatura "
                 "e afinidade populacional), já que os demais métodos são inviáveis.",
        },
        "ok": "C",
        "just_ok": "Em desastre de massa, o protocolo é comparar ante mortem e post mortem com os métodos "
                   "primários efetivamente disponíveis; resultados concordantes e documentados sustentam a "
                   "identificação, e o laudo deve declarar o alcance de cada método e o que permaneceu "
                   "inconclusivo — inclusive o genético.",
        "just": {
            "A": "Documento nas proximidades não prova que pertencia ao corpo, e reconhecimento visual por "
                 "familiar é método secundário, insuficiente para identificação positiva em carbonizado.",
            "B": "Nenhum método primário tem monopólio; aguardar indefinidamente uma análise inconclusiva "
                 "paralisa a liberação sem ganho técnico.",
            "D": "Papiloscopia comprometida não permite comparação segura; tratá-la como estabelecida "
                 "inverte a lógica da conclusão.",
            "E": "Perfil biológico é triagem: restringe e exclui, mas não individualiza.",
        },
        "fonte": "[PV] Q17, Q18, Q29 e Q39; S3; Guia DVI da INTERPOL.",
    },
]

for qq in QUESTOES:
    doc.add_heading(f"Questão {qq['n']}", level=2)
    TB(["Disciplina", "Tópico / eixo", "Dificuldade", "Tipo"],
       [["Medicina Legal", qq["eixo"], qq["dif"], "Inédita — múltipla escolha A–E"]],
       widths=[2.8, 6.8, 2.4, 4.6], fs=8)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
    for para in qq["enun"]:
        P(para, size=10)
    for k in "ABCDE":
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.6)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(f"({k})  ")
        r.bold = True
        r.font.size = Pt(10)
        r2 = p.add_run(qq["alts"][k])
        r2.font.size = Pt(10)
    P("Gabarito comentado na seção 6.", italic=True, size=9, color=MUT)
    doc.add_paragraph()

# ======================================================================================
# 5. MÓDULO C — ESQUEMAS VISUAIS
# ======================================================================================
doc.add_page_break()
doc.add_heading("5. MÓDULO C — Esquemas visuais", level=1)
P("Os cinco esquemas foram efetivamente produzidos como arquivos de imagem (PNG) e estão incorporados "
  "abaixo. Cada um é seguido de legenda com os eixos representados e a fonte de cada bloco. Os arquivos "
  "originais também ficam disponíveis isoladamente para impressão e para uso em slides.", size=10)

ESQUEMAS = [
    ("esquema_1_mecanismo_vulnerante.png",
     "Esquema 1 — Mecanismo de ação vulnerante: fluxo decisório",
     "Tipo: fluxograma decisório. Eixos: B5 (principal), B13.",
     "Legenda: a partir da morfologia da ferida, chega-se ao MECANISMO (cortante, contundente, "
     "perfurocortante); a individualização do AGENTE exige o instrumento. Blocos verdes: mecanismos; "
     "bloco creme: desdobramentos cobrados na prova; bloco vermelho: armadilhas; bloco cinza: limite técnico.",
     "Fontes dos blocos: [PV] Q26, Q27, Q33 e Q40; [AT] análise individual dessas questões."),
    ("esquema_2_asfixiologia.png",
     "Esquema 2 — Asfixiologia: quadro comparativo do sulco cervical",
     "Tipo: quadro comparativo. Eixos: B6 (principal), B4.",
     "Legenda: seis critérios de discriminação entre enforcamento, estrangulamento por laço e esganadura, "
     "com a indicação do gabarito oficial de cada questão correspondente.",
     "Fontes dos blocos: [PV] Q21 e Q38 ([GB] D e B); doutrina de asfixiologia."),
    ("esquema_3_cronotanatognose.png",
     "Esquema 3 — Cronotanatognose: linha do tempo e método integrado",
     "Tipo: linha do tempo + quadro de método. Eixos: B4 (principal).",
     "Legenda: faixas de referência dos fenômenos cadavéricos e sequência da putrefação; à esquerda, os "
     "cinco passos do método integrado; à direita, os erros punidos na prova.",
     "Fontes dos blocos: [PV] Q23, Q31, Q32 e Q36; doutrina de tanatologia.",
     "Atenção: as faixas de tempo são REFERÊNCIA doutrinária. Em situação real, a estimativa depende de "
     "temperatura, ambiente, massa corporal e causa da morte; o esquema não substitui o método."),
    ("esquema_4_identificacao_humana.png",
     "Esquema 4 — Identificação humana: hierarquia dos métodos",
     "Tipo: árvore hierárquica + fluxo. Eixos: B7 (principal), B12.",
     "Legenda: métodos primários (individualizam) e secundários (apoiam); quadro do que o perfil biológico "
     "pode e não pode fazer; protocolo DVI e escolha do método conforme o estado do corpo.",
     "Fontes dos blocos: [PV] Q16, Q17, Q18, Q29, Q39 e S3; Guia DVI da INTERPOL."),
    ("esquema_5_limites_laudo.png",
     "Esquema 5 — Limites do laudo pericial",
     "Tipo: mapa conceitual de duas esferas. Eixos: B1 (principal), B2, B11, B3.",
     "Legenda: à esquerda, a esfera técnico-médica (o que o perito deve fazer); à direita, a esfera "
     "jurídico-penal (o que não lhe cabe). Abaixo, espécies de documento, momento de elaboração e figuras "
     "auxiliares, com a regra-síntese para prova.",
     "Fontes dos blocos: [PV] Q11, Q12, Q14, Q15, Q19, Q20, Q24, Q30 e Q37; CPP, arts. 158 e 159; [AT] §7.3 "
     "(B1 é o eixo mais frequente nas alternativas corretas: 10 de 40)."),
]

for i, item in enumerate(ESQUEMAS):
    fname, titulo, tipo, legenda, fonte = item[0], item[1], item[2], item[3], item[4]
    if i > 0:
        doc.add_page_break()
    doc.add_heading(titulo, level=2)
    P(tipo, size=9, italic=True, color=MUT)
    doc.add_picture(os.path.join(HERE, fname), width=Cm(16.4))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    P(legenda, size=9)
    P(fonte, size=8.5, italic=True, color=MUT)
    if len(item) > 5:
        P(item[5], size=8.5, italic=True, bold=True, color=ACC)

# ======================================================================================
# 6. GABARITO COMENTADO
# ======================================================================================
doc.add_page_break()
doc.add_heading("6. Gabarito comentado (seção separada)", level=1)
P("Para cada questão: resposta correta, justificativa, análise de cada distrator e fonte verificável.", size=10)

for qq in QUESTOES:
    doc.add_heading(f"Questão {qq['n']} — gabarito: {qq['ok']}", level=2)
    P(f"Eixo: {qq['eixo']} · Dificuldade: {qq['dif']}", size=9, italic=True, color=MUT)
    P("Resposta correta", bold=True, size=10, sa=1)
    P(f"({qq['ok']}) — {qq['alts'][qq['ok']]}", size=10)
    P("Justificativa", bold=True, size=10, sa=1)
    P(qq["just_ok"], size=9.5)
    P("Por que cada distrator está incorreto", bold=True, size=10, sa=1)
    for k in "ABCDE":
        if k == qq["ok"]:
            continue
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.5)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(f"({k}) ")
        r.bold = True
        r.font.size = Pt(9.5)
        r2 = p.add_run(qq["just"][k])
        r2.font.size = Pt(9.5)
    P(f"Fonte: {qq['fonte']}", size=9, italic=True)
    RULE()

doc.add_heading("Conferência de unicidade do gabarito", level=2)
TB(["Questão", "Gabarito", "Eixo", "Há mais de uma correta?", "Há questão sem correta?", "Pista involuntária?"],
   [["1", "B", "B1", "Não — os distratores erram por competência ou por omissão", "Não", "Não; todas as "
     "alternativas têm extensão e forma equivalentes"],
    ["2", "A", "B5", "Não — cada alternativa é uma associação fechada de três mecanismos", "Não",
     "Não; a ordem dos mecanismos varia entre as alternativas"],
    ["3", "C", "B4", "Não — apenas uma alternativa descreve método integrado com intervalo", "Não",
     "Não; a alternativa D usa método válido e erra no “exato” e no “dispensar”"],
    ["4", "C", "B7", "Não — apenas uma respeita AM × PM com limites declarados", "Não",
     "Não; nenhuma alternativa repete termos da fonte"]],
   widths=[1.3, 1.5, 1.3, 5.1, 3.4, 4.0], fs=8)

# ======================================================================================
# 7. CONFERÊNCIA FINAL
# ======================================================================================
doc.add_page_break()
doc.add_heading("7. Conferência final do lote (Prompt02, seção 7)", level=1)
TB(["Item conferido", "Resultado"],
   [["Aderência às fontes", "Sim: cada tópico do resumo e cada questão indicam a fonte. Nenhum dispositivo "
     "legal, autor, data ou página foi citado sem verificação."],
    ["Consistência dos eixos", "Sim: todos os eixos usados (B1, B2, B4, B5, B6, B7, B11, B12, B13) constam da "
     "matriz do [AT]."],
    ["Quantidade solicitada", "Sim: 4 questões objetivas A–E, exatamente as solicitadas."],
    ["Unicidade do gabarito", "Verificada questão por questão (quadro acima)."],
    ["Explicação dos distratores", "Sim: cada alternativa incorreta tem justificativa própria."],
    ["Correspondência entre figuras e texto", "Sim: cada esquema tem legenda, indicação dos eixos e fonte; "
     "os números citados nas legendas conferem com o [AT] v2."],
    ["Coerência entre os três produtos", "Verificada: todo eixo cobrado nas questões aparece no resumo e tem "
     "esquema correspondente; nenhum esquema introduz tema ausente do resumo."],
    ["Limitações declaradas", "Sim: [ET] ausente; [PR] ausente; [GB] preliminar; faixas de tempo do Esquema 3 "
     "são referência doutrinária."]],
   widths=[5.6, 10.8], fs=8.5)

doc.add_heading("Divergências sinalizadas e não corrigidas", level=2)
B("Q7 de [PV]: o gabarito oficial indica D, e a redação do item se aproxima da definição de “alerta”. "
  "Mantido o gabarito oficial no [AT] e registrada a ressalva, por não caber ao material de estudo alterar "
  "gabarito de banca.")
B("As faixas de tempo do Esquema 3 são referência doutrinária e variam entre autores; foram apresentadas "
  "como ordem de grandeza, não como valores fixos.")
B("O material cobre 8 eixos de 18. Os demais (A1–A5, B3, B8, B9, B10) aparecem apenas como menção no "
  "resumo, porque pertencem a outros blocos ou têm incidência menor — não foram silenciosamente omitidos.")

doc.add_heading("8. Encerramento", level=1)
P("Produtos entregues", bold=True, size=10, sa=2)
B("MÓDULO A — resumo com objetivos, conceitos, regras e exceções, quadro comparativo, síntese e referências.")
B("MÓDULO B — 4 questões inéditas, nível intermediário, com gabarito comentado em seção separada.")
B("MÓDULO C — 5 esquemas visuais em imagem, com legenda e fonte.")
P("Pendências", bold=True, size=10, sa=2)
B("Matriz oficial de eixos temáticos [ET]: sem ela, a seleção de tópicos permanece orientada por matriz provisória.")
B("Padrão de resposta [PR] e gabarito definitivo: não disponíveis; quando publicados, as questões podem ser "
  "recalibradas.")
B("Revisão humana especializada de todo o material e do gabarito.")
P("Outras disciplinas identificadas na prova: Saúde Coletiva / SUS (Q1–10). Apenas no edital, para outro "
  "perfil: Odontologia Legal. Nenhuma foi trabalhada neste lote.", size=10)
P("Qual disciplina você deseja trabalhar agora e quais produtos deseja gerar?", bold=True, size=10.5, color=ACC)

doc.add_paragraph()
P("Nota de verificação: material gerado a partir de [PV], [GB], [ED] e [AT] v2. Questões inéditas, sem "
  "vínculo com a banca. A classificação temática é interpretativa. Revisão humana obrigatória.",
  size=8, italic=True, color=MUT)

OUT = os.path.join(HERE, "2026-12-11_Prompt02_Medicina_Legal_Questoes_Resumo_Esquemas.docx")
doc.save(OUT)
print("OK ->", OUT)
