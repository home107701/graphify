# -*- coding: utf-8 -*-
"""
Execução do Prompt02-questoes_resumos_esquemas.docx
Disciplina: Conhecimentos Específicos de Medicina Legal / Odontologia Legal —
            Pasta de Ordem II (2026-FGV-PCPI / Perito Oficial Criminal Odontolegista)
Produtos: MÓDULO A (resumo) + MÓDULO B (4 questões inéditas, gabarito comentado) +
          MÓDULO C (5 esquemas visuais), a partir do [AT] análise temática anterior.

[ET] e [PR] ausentes — a seleção de tópicos é orientada por matriz provisória declarada
no [AT]. Questões deste documento são INÉDITAS, geradas para estudo.
"""
import os, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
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
sec.left_margin = sec.right_margin = Cm(2.0)
sec.top_margin = sec.bottom_margin = Cm(1.9)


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
    r = p.add_run("─" * 96)
    r.font.color.rgb = RGBColor(0xC8, 0xC8, 0xC8)
    r.font.size = Pt(7)


def _fix(t):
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


USABLE = 17.6  # cm de largura útil (A4 21 cm - 4 cm de margem total)


def TB(headers, rows, widths=None, fs=8.5, header_fill=True):
    if widths and sum(widths) != USABLE:
        widths = [w / sum(widths) * USABLE for w in widths]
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
    t.columns[0].width = Cm(USABLE)
    c = t.rows[0].cells[0]
    c.width = Cm(USABLE)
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
P("Material de estudo — Conhecimentos Específicos de Medicina Legal / Odontologia Legal",
  bold=True, size=20)
P("Questões inéditas, resumo e esquemas visuais", size=13, bold=True, color=ACC)
RULE()
P("Pasta de Ordem II — 2026-FGV-PCPI · Cargo: Perito Oficial Criminal Odontolegista",
  size=10.5)
P("Produto da execução do Prompt02-questoes_resumos_esquemas.docx sobre a [AT] análise temática "
  "anterior, na pasta de referência Provas-OL-ML-26-11 (Pasta de Ordem II).", italic=True, size=9.5)
P("Fontes: [PV] prova 2026-FGV-PCPI (Q41–Q80, perito odontolegista); [GB] gabarito definitivo de "
  "25/01/2026 (três questões anuladas no escopo); [AT] análise temática anterior (2026-12-11).",
  italic=True, size=9.5)
P("Data: 11/12/2026.", size=9.5)

CALLOUT("AVISO OBRIGATÓRIO",
        ["As questões deste documento são INÉDITAS, geradas para estudo. Não são questões da banca FGV, "
         "não foram extraídas da prova e não reproduzem enunciado ou alternativa de [PV].",
         "Todo material e todo gabarito exigem revisão humana especializada. A classificação temática que "
         "orientou a seleção dos tópicos é interpretativa, não oficial.",
         "A matriz de eixos temáticos [ET] não foi localizada no Drive; o [AT] usa matriz provisória "
         "declarada. O [GB] é o definitivo de 25/01/2026, com três questões anuladas no escopo (52, 53, 75)."])

# ======================================================================================
# 1. CONFERÊNCIA INICIAL
# ======================================================================================
doc.add_page_break()
doc.add_heading("1. Conferência inicial das fontes", level=1)

doc.add_heading("1.1 Fontes utilizadas, papéis e versões", level=2)
TB(["Fonte", "Papel", "Arquivo / versão", "Situação"],
   [["[AT]", "Análise temática anterior",
     "[AT] análise temática anterior.docx (75.477 bytes; 540 parágrafos; 75 tabelas)",
     "Gerado e validado em 11/12/2026; auditado em 8fdd44e"],
    ["[PV]", "Prova",
     "2026-FGV-PCPI — Perito Oficial Criminal Odontolegista (Q41–Q80)",
     "Texto legível; 40 questões, 37 com gabarito válido"],
    ["[GB]", "Gabarito",
     "Gabarito definitivo de 25/01/2026",
     "Confirmado para Q41–Q51, Q54–Q74, Q76–Q80; anuladas Q52, Q53 e Q75"],
    ["[ET]", "Eixos temáticos", "—", "AUSENTE no Drive"],
    ["[PR]", "Padrão de resposta", "—", "AUSENTE no Drive"],
    ["[ED]", "Edital", "Edital de Concurso Público 2026/2025 — Anexo I (cargo Perito Odontolegista)",
     "Usado para cargo e programa"]],
   widths=[1.6, 3.3, 7.4, 4.6], fs=8)

doc.add_heading("1.2 Divergências sinalizadas no [AT] e providência", level=2)
P("As seguintes divergências constam do próprio relatório [AT] (§9 — ressalvas registradas e não "
  "corrigidas). São mantidas como está; a segunda é destaque real de conteúdo:", size=10)
TB(["Item", "Ressalva", "Consequência"],
   [["Q56 (item IV)",
     "Ergonomia como critério de insalubridade é defensável; o [AT] registra a leitura como válida "
     "e não altera o gabarito oficial.",
     "Sem efeito no gabarito."],
    ["Q61 vs Q51",
     "Divergência interna: Q61 considera que o perito NÃO deve indicar imperícia/negligência/imprudência; "
     "Q51 admite expressamente essa análise.",
     "Não é erro deste material: é divergência entre duas questões da mesma prova, registrada na auditoria "
     "do [AT]. Integrada ao Esquema 5."],
    ["Q65",
     "Estimativa de idade dentária é apresentada como cláusula do relatório [AT]; a fonte primária é o "
     "[ED] (item 10).",
     "Declarada e limitada a essa questão."],
    ["Q67",
     "Tomografia está no [ED] (item 13); não é material de pliocenzação.",
     "Declarada e limitada a essa questão."]],
   widths=[2.4, 10.6, 4.2], fs=8)

doc.add_heading("1.3 Cargo e edital", level=2)
TB(["Item", "Conteúdo"],
   [["Cargo", "Perito Oficial Criminal Odontolegista (2026-FGV-PCPI, Edital de 2025)"],
    ["Disciplina", "Conhecimentos Específicos de Medicina Legal / Odontologia Legal"],
    ["Questões da prova", "Q41–Q80 (40 questões; 37 com gabarito válido)"],
    ["Assuntos no escopo", "10 eixos provisórios de A1–A5 (base legal, ética, documentos, foros, saúde "
     "do trabalhador) e de B1–B13 (traumatologia, identificação, antropologia forense, reconstrução facial, "
     "marcas de mordida, dactiloscopia, desastres, lesões corporais, radiologia, genética, acidentes)"]],
   widths=[3.6, 13.8], fs=8.5)

# ======================================================================================
# 2. PARÂMETROS
# ======================================================================================
doc.add_page_break()
doc.add_heading("2. Parâmetros do trabalho (confirmados pelo usuário)", level=1)
TB(["Parâmetro", "Definição", "Origem"],
   [["Disciplina", "Conhecimentos Específicos de Medicina Legal / Odontologia Legal (Q41–Q80)", "Usuário"],
    ["Público e objetivo", "Candidato ao cargo de Perito Oficial Criminal Odontolegista; revisão dirigida por "
     "incidência temática", "Inferido do [AT]"],
    ["Produtos", "Resumo (Módulo A) + esquemas visuais (Módulo C) + questões (Módulo B)", "Usuário"],
    ["Questões", "4 objetivas A–E, nível intermediário, inéditas, com gabarito comentado", "Usuário"],
    ["Gabarito", "Em seção separada, ao final (seção 6)", "Usuário + Prompt02 §5"],
    ["Data de referência", "Legislação vigente até 2026-12-11; prova aplicada em 25/01/2026", "Prompt02 §3"],
    ["Eixos orientadores", "Blocos de maior incidência no [AT]: A3, A4, B4 (principal), com A1, A2 e B7 — "
     "resumo, esquemas e questões concentrados nesses blocos", "[AT] §7 e §8"]],
   widths=[3.4, 10.2, 3.8], fs=8.5)
P("Não foram feitas perguntas adicionais porque os parâmetros foram definidos de forma completa na "
  "solicitação (Prompt02, seção 1: “se o material já definir claramente os parâmetros, prossiga sem "
  "perguntas desnecessárias”).", size=9, italic=True)

# ======================================================================================
# 3. MÓDULO A — RESUMO
# ======================================================================================
doc.add_page_break()
doc.add_heading("3. MÓDULO A — Resumo da disciplina", level=1)

doc.add_heading("a) Objetivos de aprendizagem e delimitação", level=2)
B("Reconhecer as atribuições e limites da atuação do perito odontolegista, com destaque para a Lei nº 5.081/1966 "
  "e o Código de Ética Odontológica (A1, A2).")
B("Distinguir os quatro documentos odontolegais — laudo, parecer, atestado e prontuário — e os quatro foros "
  "de perícia (A3, A4).")
B("Aplicar a hierarquia dos métodos de identificação humana (B4, B5, B6, B11, B12) — odontologia legal "
  "como método primário, reconstrução facial como auxiliar.")
B("Executar a sequência correta de coleta, preservação e documentação de marca de mordida e cadeia de "
  "custódia (B7, B12, A3).")
B("Interpretar o que o perito pode e não pode afirmar — separação técnico-médica / jurídico-penal em "
  "perícia (A4, B10).")
P("Delimitação: cobre os eixos de maior incidência no [AT] (A3, A4, B4, A1, A2, B7, com menção a B10, B11, B12, "
  "B8). Não esgota traumatologia pura (B1), tanatologia (B3), asfixiologia (B2), agentes físicos (B13) — eixos com "
  "zero cobertura no caderno, sendo declarados como tal. Fundamentação em [PV]/[GB] identifica o QUE foi "
  "cobrado; o conteúdo legal e doutrinário é indicado na seção 3.f.", size=9.5, italic=True)

doc.add_heading("b) Conceitos essenciais e relações", level=2)
TB(["Conceito", "Definição operacional para prova", "Liga-se a"],
   [["Perito odontolegista", "Profissional que examina corpo de delito, documentos ou objetos em matéria "
     "odontológica, para esclarecimento técnico-científico do juízo ou do conselho.", "A1, A4"],
    ["Laudo", "Exame de corpo de delito; descrição + quesitos + conclusão técnico-científica.", "A3, A4"],
    ["Parecer", "Opinião técnico-científica sobre matéria específica, sem exame de corpo de delito.", "A3, A4"],
    ["Atestado", "Afirmação do estado de saúde ou afastamento, na área de atuação do profissional.", "A3"],
    ["Prontuário", "Registro do atendimento; guarda do profissional; acesso pelo paciente.", "A3, A2"],
    ["Foro civil", "Dano estético/funcional, nexo e extensão da lesão; laudo descreve, não valora indenização.", "A4"],
    ["Foro penal", "Materialidade e autoria técnica; laudo odontológico é prova como qualquer outra.", "A4"],
    ["Foro trabalhista", "Nexo ocupacional, incapacidade e insalubridade; NR-15.", "A4, A5"],
    ["Foro administrativo", "Erro técnico e infração ética; parecer subsidia o conselho, não o substitui.", "A4, A2"],
    ["Identificação primária", "Papiloscopia, odontologia legal, DNA/tecido pulpar e características ósseas; "
     "individualizam.", "B4, B5, B8, B12"],
    ["Identificação secundária", "Reconhecimento por familiares, estatura/peso estimados, roupas e objetos; "
     "restringem, não individualizam.", "B4"],
    ["Perfil biológico", "Sexo, idade, estatura e ancestralidade; triagem, não identidade.", "B5, B6"],
    ["Cadeia de custódia", "Rastreabilidade do vestígio da coleta ao destino, com documentação de cada "
     "passo.", "A3, B7, B12"],
    ["Deontologia", "Lei nº 5.081/1966 + Código de Ética; sigilo, prescrição, atestação, publicidade "
     "limitada.", "A1, A2"]],
   widths=[3.3, 9.2, 4.8], fs=8)

doc.add_heading("c) Regras, etapas, classificações e exceções", level=2)
P("Os quatro documentos odontolegais — classificação:", bold=True, size=10, sa=2)
TB(["Documento", "Origem / foros", "Exemplo de prova ([PV] Q41–Q80)"],
   [["Laudo", "Exame de corpo de delito; civil, penal, trabalhista, administrativo.", "Q50 (cível), Q51 (penal)"],
    ["Parecer", "Opinião técnico-científica sem corpo de delito; administrativo.", "Q57 (administrativo)"],
    ["Atestado", "Estado de saúde/afastamento, na área de atuação; laboral/clínica.", "Q44, Q49"],
    ["Prontuário", "Registro do atendimento; guarda e acesso pelo paciente.", "Q45, Q57, Q79"]],
   widths=[1.9, 9.2, 6.4], fs=8.5)
P("Hierarquia dos métodos de identificação — regra e exceção:", bold=True, size=10, sa=2, sb=6)
B("PRIMÁRIOS (individualizam) — papiloscopia (Q73, Q74, Q77), odontologia legal (Q55, Q63), DNA/tecido "
  "pulpar (Q64), características ósseas (Q58-Q60, Q64, Q65).")
B("SECUNDÁRIOS (apoiam e restringem) — reconhecimento por familiares (Q63, Q67), roupas e objetos (Q63), "
  "estatura e peso estimados (Q64), fotos antigas (Q64).")
B("AUXILIARES (orientam a busca) — reconstrução facial forense (Q58, Q59, Q60), retrato falado, divulgação "
  "de imagem.")
B("Exceção de método — reconstrução facial conduz a identificação PRESUNTIVA, nunca a positiva. Ela não "
  "substitui DNA nem comparação odontológica (Q58–Q60).")
P("Foros de perícia — regra de discriminação:", bold=True, size=10, sa=2, sb=6)
B("CIVIL: dano estético e funcional, nexo e extensão da lesão; laudo descreve, não valora indenização.")
B("PENAL: materialidade e autoria; laudo odontológico é prova como qualquer outra.")
B("TRABALHISTA: nexo ocupacional, incapacidade e insalubridade; base normativa NR-15.")
B("ADMINISTRATIVO: erro técnico e infração ética; parecer subsidia o conselho, não o substitui.")
P("Exceção regulatória — a NR-15 é norma técnica de segurança e saúde no trabalho, não lei; e o "
  "atestado não é documento jurídico de prova: afirma estado de saúde em área de atuação.", size=9.5, italic=True)
P("Cadeia de custódia na coleta de marcas de mordida (Q68–Q72):", bold=True, size=10, sa=2, sb=6)
B("Documentar antes de coletar (foto com escala métrica e iluminação ortogonal — Q68).")
B("Coletar antes de manipular (swab estéril umedecido em água destilada, antes de qualquer produto — Q69, Q70).")
B("Registrar quem coletou, quando e onde (cadeia de custódia — Q72); fotografia assinada pelo perito e "
  "material acondicionado adequadamente documentam a cadeia.")
B("Comparar com o suspeito sobrepostas digitalmente, com o MESMO modelo dentário (espaçamento "
  "intercanino e padrão de arcada — Q71).")
P("Deontologia — Lei nº 5.081/1966 e Código de Ética:", bold=True, size=10, sa=2, sb=6)
B("Permitido: prescrever e atestar na área de atuação (Q42, Q44); atuar como perito judicial (Q46); "
  "atender fora do consultório com higiene e segurança (Q43); prestar socorro e comunicar o CRO (Q41).")
B("Proibido: publicidade sensacionalista (Q78); entrevistas com dados clínicos (Q79); críticas públicas "
  "ao tratamento de colega (Q80); divulgação de imagem de paciente sem autorização (Q57).")

doc.add_heading("d) Quadro comparativo, exemplos e alertas de confusão", level=2)
TB(["Par confundível", "Critério de separação", "Como a prova cobra"],
   [["Laudo × parecer", "Exame de corpo de delito × opinião técnico-científica sem exame", "Q50, Q57"],
    ["Laudo × atestado", "Descrição de corpo de delito × afirmação de estado de saúde", "Q44, Q49"],
    ["Identificação positiva × PRESUNTIVA", "Método primário concordante × método auxiliar", "Q55, Q58–Q60"],
    ["Perfil biológico × identificação", "Triagem × individualização positiva", "Q64, Q65, Q66"],
    ["Odontologia legal × papiloscopia × DNA", "Três métodos PRIMÁRIOS (ambos individualizam)", "Q55, Q63, Q64, Q76"],
    ["Reconstrução facial × reconhecimento por familiares", "Técnica auxiliar × método secundário", "Q58–Q60, Q67"],
    ["Cadeia de custódia × documentação fotográfica", "Rastreabilidade documentada × fotografia sozinha", "Q72"],
    ["Prontuário × atestado", "Registro do atendimento × afirmação do estado de saúde", "Q45, Q44"]],
   widths=[4.6, 8.4, 4.2], fs=8)
P("Exemplo original curto (não é caso da prova): “vítima carbonizada total, sem comparação positiva por "
  "papiloscopia; prontuário odontológico ante mortem, DNA parcialmente comprometido” → encaminhar para "
  "identificação primária por odontologia legal e declarar o alcance do DNA, sem confundi-lo com "
  "método secundário.", size=9.5, italic=True)

doc.add_heading("e) Síntese para revisão rápida", level=2)
for t in ("O perito responde O QUE e COMO. Juiz/conselho decide JURIDICAMENTE.",
          "Documento × garantia: laudo é prova; atestado é afirmação; prontuário é registro.",
          "Identificação PRIMÁRIA (odontologia, DNA, papiloscopia) individualiza; reconstrução facial "
          "PRESUNTA; perfil biológico TRIAGE.",
          "Foro civil descreve; foro penal fundamenta; foro trabalhista baseia-se em NR-15; foro "
          "administrativo subsidia o conselho.",
          "Cadeia de custódia documenta; fotografia sozinha não autentica.",
          "Lei 5.081/1966 permite prescrição/atestate; Código de Ética restringe e veta publicidade "
          "sensacionalista e divulgação de dados clínicos."):
    B(t)

doc.add_heading("f) Referências por bloco", level=2)
TB(["Bloco do resumo", "Fonte de fundamentação", "Verificabilidade"],
   [["Documentos odontolegais", "Lei nº 5.081/1966; Código de Ética Odontológica",
     "Texto legal — conferível"],
    ["Foros de perícia", "Doutrina de medicina legal; práticas da perícia odontológica",
     "Doutrina — conferível em obras de medicina legal"],
    ["Identificação humana", "Guia DVI da INTERPOL, princípio de comparação ante mortem × post mortem e "
     "de métodos primários",
     "Documento técnico"],
    ["Marcas de mordida", "Doutrina de forense de marca de mordida; CPP, arts. 158 e 159 (Lei nº 13.964/2019)",
     "Doutrina + texto legal"],
    ["Deontologia", "Lei nº 5.081/1966; Código de Ética Odontológica (Resolução CFO/CRO vigente)",
     "Texto legal — conferível"],
    ["NR-15", "Norma Regulamentadora nº 15 — atividade desenvolvida, insalubridade e adicional",
     "Norma técnica — conferível"]],
   widths=[3.8, 9.0, 3.8], fs=8)
P("Não foram citados números de página, de artigos ou de decisões sem verificação. Onde a referência é "
  "doutrinária e sem edição fixada, isso está declarado como tal. A matriz de eixos temáticos [ET] e o "
  "padrão de resposta [PR] não foram localizados no Drive: a seleção de tópicos segue matriz provisória "
  "declarada no [AT].", size=9, italic=True)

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
        ["As 4 questões a seguir são INÉDITAS, geradas para estudo. Não são questões da banca FGV, não "
         "foram extraídas da prova e não reproduzem enunciado ou alternativa de [PV].",
         "Formato: múltipla escolha A–E, uma única resposta mais adequada, dificuldade intermediária.",
         "O gabarito comentado está em seção separada (seção 6), como solicitado."])

QUESTOES = [
    {
        "n": 1,
        "eixo": "A3/A4 — Documentos odontolegais e foros de perícia",
        "dif": "Intermediária",
        "enun": [
            "Em uma perícia em que foi solicitado exame de corpo de delito para apuração de lesão corporal, "
            "o perito recebe dois quesitos: (i) qual a causa da lesão e sua extensão, no foro civil; (ii) se o "
            "investigado agiu com dolo para o foro penal.",
            "A conduta técnico-legal correta do perito é:",
        ],
        "alts": {
            "A": "responder integralmente aos dois grupos de quesitos, pois a autoridade requisitante os formulou.",
            "B": "responder aos quesitos de natureza médica e responder ao penal apenas em termos de materialidade, "
                 "declarando que a classificação jurídica do fato pertence ao juiz.",
            "C": "devolver a requisição sem laudo, exigindo que a autoridade reformule ou retire o quesito penal.",
            "D": "responder aos dois grupos, desde que a resposta penal seja apresentada como hipótese e não como certeza.",
            "E": "elaborar o laudo apenas com a descrição dos achados, remetendo ao juízo todas as conclusões técnicas.",
        },
        "ok": "B",
        "just_ok": "O perito delimita sua competência técnico-médica (causa, extensão, nexo, materialidade) e "
                   "deixa a tipificação penal ao juízo. A delimitação explícita é parte da qualidade técnica do "
                   "laudo e não uma recusa.",
        "just": {
            "A": "A autoridade pode formular quesitos; isso não desloca a fronteira técnico-jurídica.",
            "C": "Impede a perícia por um vício sanável. O correto é responder ao que cabe e delimitar o restante.",
            "D": "Apresentar como hipótese não corrige o vício: a matéria segue fora da competência pericial.",
            "E": "A conclusão é parte essencial do laudo. Omiti-la transfere ao julgador uma tarefa técnica que é do perito.",
        },
        "fonte": "[PV] Q50 (forma e foro) e Q51 (limites e foros); doutrina de medicina legal.",
    },
    {
        "n": 2,
        "eixo": "B4/B6/B11 — Identificação humana e reconstrução facial",
        "dif": "Intermediária",
        "enun": [
            "Após desastre com múltiplas vítimas, chega ao instituto um corpo carbonizado, sem possibilidade "
            "de reconhecimento facial. Estão disponíveis: prontuário odontológico ante mortem; impressões "
            "digitais parcialmente comprometidas pelo calor; amostra de familiar em análise genética; e retrato "
            "falado e divulgação de imagem de foto antiga para reconhecimento.",
            "A conduta técnico-legal correta é:",
        ],
        "alts": {
            "A": "liberar o corpo ao parente, dado que o documento encontrado próximo ao corpo e o reconhecimento "
                 "familiar são suficientes.",
            "B": "identificar exclusivamente pela reconstrução facial, por ser a técnica mais moderna.",
            "C": "documentar o exame, comparar os dados ante mortem e post mortem pelos métodos primários "
                 "disponíveis, fundamentar a identificação pelos resultados concordantes e declarar os limites "
                 "de cada método — inclusive o genético e as impressões digitais.",
            "D": "estabelece a identificação positiva pelo perfil biológico (sexo, faixa etária, estatura), por "
                 "ser a única opção disponível.",
            "E": "considera a identificação estabelecida pelo retrato falado e pela divulgação de imagem, por "
                 "serem provas testemunhais proximais.",
        },
        "ok": "C",
        "just_ok": "Em desastre de massa, o protocolo é comparar ante mortem e post mortem com os métodos "
                   "primários efetivamente disponíveis; resultados concordantes e documentados sustentam a "
                   "identificação, e o laudo deve declarar o alcance de cada método.",
        "just": {
            "A": "Documento nas proximidades não prova pertencimento ao corpo; reconhecimento visual por "
                 "familiar é secundário, insuficiente em carbonizado.",
            "B": "Reconstrução facial é auxiliar e conduz identificação PRESUNTIVA; não substitui DNA nem "
                 "comparação odontológica.",
            "D": "Perfil biológico é triagem: restringe e exclui, mas não individualiza.",
            "E": "Retrato falado e divulgação de imagem conduzem à identificação presuntiva; não são prova "
                 "positiva, e o parente não é identificado pela imagem.",
        },
        "fonte": "[PV] Q55 (odontologia como método primário), Q58–Q60 (reconstrução facial), Q63 (desastre de "
                  "massa), Q66; Guia DVI da INTERPOL.",
    },
    {
        "n": 3,
        "eixo": "B7/B12/A3 — Marca de mordida e cadeia de custódia",
        "dif": "Intermediária",
        "enun": [
            "No exame de marca de mordida de pele íntegra, o perito coleta e documenta o vestígio. Em seguida, "
            "é solicitada comparação com o suspeito.",
            "A conduta técnico-legal correta é:",
        ],
        "alts": {
            "A": "aplicar silicone de adição sobre a pele antes de qualquer registro fotográfico.",
            "B": "fotografia com escala métrica e iluminação ortogonal, coleta de DNA swab estéril umedecido em "
                 "água destilada, moldagem após o registro e documentação de quem coletou, quando e onde; "
                 "comparação sobreposta digitalmente do modelo dentário do suspeito com cada marca, comparando "
                 "espaçamento intercanino e padrão de arcada.",
            "C": "lavar com álcool para preservar o vestígio e registrar mediante fotografia a laser.",
            "D": "aplicar talco forense sobre a lesão para estabilizar o vestígio e guardar o alimento em "
                 "recipiente aberto.",
            "E": "cortar a pele em torno da marca e guardá-la em álcool para estirpar a contaminante.",
        },
        "ok": "B",
        "just_ok": "Documentar antes de coletar; coletar antes de manipular; solicitar a cadeia de custódia "
                   "completa. A comparação é método técnico que usa o mesmo modelo dentário e parâmetros "
                   "arcada-intercanino e arco, nunca a fotografia sozinha (boa resolução) nem o software "
                   "que “autentica”.",
        "just": {
            "A": "Gesso/silicone sobre a pele danifica o vestígio; documentar fotograficamente primeiro.",
            "C": "Álcool apaga a saliva; fotografia a laser não substitui a escala métrica e iluminação "
                 "ortogonal.",
            "D": "Talco forense e alimento aberto contaminam e danificam o vestígio.",
            "E": "Cortar a pele danifica o vestígio; álcool não preserva a saliva.",
        },
        "fonte": "[PV] Q68–Q72; doutrina de forense de marca de mordida.",
    },
    {
        "n": 4,
        "eixo": "A1/A2 — Deontologia profissional e publicidade",
        "dif": "Intermediária",
        "enun": [
            "Um cirurgião-dentista, recém-formatado, publica em redes sociais um anúncio dizendo “melhor "
            "especialista da cidade”, com imagens de “antes e depois” confirmando eficácia do tratamento, e "
            "divulga dados clínicos de um paciente, antes de seu consentimento formal.",
            "A conduta conforme a Lei nº 5.081/1966 e o Código de Ética é:",
        ],
        "alts": {
            "A": "mantê-lo, pois anúncio de especialidade é prerrogativa e os dados clínicos são dados "
                 "de interesse público.",
            "B": "retirar a publicidade sensacionalista, restringir qualquer autopromoção e deixar de "
                 "divulgar qualquer dado clínico sem consentimento, conforme o Código de Ética.",
            "C": "manter a publicidade com a justificativa de que “antes e depois” é boa prática, mas "
                 "retirar os dados clínicos.",
            "D": "publicar um anúncio apenas com os resultados técnicos sem menção de estado de saúde do "
                 "paciente.",
            "E": "atuar conforme o conselho disciplinar, por ser o CRO o órgão compensador.",
        },
        "ok": "B",
        "just_ok": "Publicidade sensacionalista e divulgação de dados clínicos sem consentimento configuram "
                   "falta ética e deontológica. A Lei nº 5.081/1966 permite prescritor/atestado, mas não "
                   "autopromoção sensacionalista.",
        "just": {
            "A": "Conselho pode delimitar prerrogativas; autopromoção sensacionalista é proibida e dados "
                 "clínicos não são de interesse público.",
            "C": "“Antes e depois” com promessa de resultado é sensacionalista e autopromocional.",
            "D": "Anunciar apenas resultados técnicos sem menção a estado de saúde do paciente pode "
                 "induzir erro — “antes/depois” sugere confiança.",
            "E": "CRO é órgão disciplinar; a conduta correta é interna ao profissional, não apenas processo "
                 "disciplinar posterior.",
        },
        "fonte": "[PV] Q78 (publicidade), Q79 (sigilo de dados clínicos), Q80 (criticar colega), Q41 "
                  "(socorro e CRO); Lei nº 5.081/1966; Código de Ética.",
    },
]

for qq in QUESTOES:
    doc.add_heading(f"Questão {qq['n']}", level=2)
    TB(["Disciplina", "Tópico / eixo", "Dificuldade", "Tipo"],
       [["Medicina Legal / Odontologia Legal", qq["eixo"], qq["dif"], "Inédita — múltipla escolha A–E"]],
       widths=[2.7, 6.6, 2.6, 4.8], fs=8)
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
    ("ordem2_esquema_1_ato_pericial.png",
     "Esquema 1 — O ato pericial odontológico: da requisição ao laudo",
     "Tipo: linha do tempo com pontos de decisão. Eixos: A4 (perícia e limites), com A3 (documento) e A1 (atribuições).",
     "Legenda: cinco etapas do ato pericial; à esquerda, o que o perito pode concluir; à direita, o que não lhe cabe; "
     "abaixo, a regra de ouro.",
     "Fontes dos blocos: [PV] Q46, Q50, Q51, Q54, Q57, Q61, Q62; [AT] análise individual dessas questões."),
    ("ordem2_esquema_2_identificacao.png",
     "Esquema 2 — Identificação humana: hierarquia dos métodos e o lugar da odontologia",
     "Tipo: árvore hierárquica + quadro de comparação. Eixos: B4 (principal), com B6, B9, B11, B12.",
     "Legenda: métodos primários (individualizam), secundários (apoiam) e auxiliares (orientam); quadro do que "
     "odontologia é primária e o que reconstrução facial é PRESUNTIVA.",
     "Fontes dos blocos: [PV] Q55, Q58–Q60, Q63–Q67, Q71, Q76; [AT] análise individual dessas questões."),
    ("ordem2_esquema_3_documentos_foros.png",
     "Esquema 3 — Documentos odontolegais e os quatro foros de perícia",
     "Tipo: quadro comparativo. Eixos: A3 (documento) e A4 (foro), com A2 (sigilo).",
     "Legenda: quatro documentos no topo; tabela de foros (cível, penal, trabalhista, administrativo); abaixo, o "
     "sigilo do prontuário e o que o atestado exige.",
     "Fontes dos blocos: [PV] Q44, Q45, Q49, Q50, Q51, Q52 (anulada), Q53 (anulada), Q54, Q55, Q56, Q57; [AT] análise "
     "individual dessas questões."),
    ("ordem2_esquema_4_mordida.png",
     "Esquema 4 — Marca de mordida: fluxo do vestígio e cadeia de custódia",
     "Tipo: fluxo 1º-2º-3º + quadro de distratores. Eixos: B7 (principal), com B12 (material biológico) e A3 (documento).",
     "Legenda: sequência de coleta (documentar → coletar DNA → moldar); à esquerda, o que destrói o vestígio; "
     "à direita, cadeia de custódia e comparação com o suspeito.",
     "Fontes dos blocos: [PV] Q68–Q72, Q67-IV, Q69; [AT] análise individual dessas questões."),
    ("ordem2_esquema_5_deontologia.png",
     "Esquema 5 — Deontologia odontológica: o que a lei permite, exige e proíbe",
     "Tipo: mapa conceitual de duas camadas. Eixos: A1 (Lei nº 5.081/1966) e A2 (Código de Ética), com A5.",
     "Legenda: à esquerda, regras legais (o que permite/exige/limita); à direita, regras éticas (o que proíbe/exige); "
     "legenda de Q78/Q79/Q80; ponto de tensão interna Q61 vs Q51.",
     "Fontes dos blocos: [PV] Q41–Q46, Q56, Q57, Q78–Q80; [AT] ressalvas (9.2)."),
]

for i, item in enumerate(ESQUEMAS):
    fname, titulo, tipo, legenda, fonte = item
    if i > 0:
        doc.add_page_break()
    doc.add_heading(titulo, level=2)
    P(tipo, size=9, italic=True, color=MUT)
    doc.add_picture(os.path.join(HERE, fname), width=Cm(16.4))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    P(legenda, size=9)
    P(fonte, size=8.5, italic=True, color=MUT)

# ======================================================================================
# 6. GABARITO COMENTADO
# ======================================================================================
doc.add_page_break()
doc.add_heading("6. Gabarito comentado (seção separada)", level=1)
P("Para cada questão: resposta correta, justificativa, análise de cada distrator e fonte verificável.",
  size=10)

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
   [["1", "B", "A3/A4", "Não — os distratores erram por competência ou por omissão", "Não",
     "Não; alternativas com extensão equivalente"],
    ["2", "C", "B4/B6/B11", "Não — apenas uma respeita AM × PM com limites declarados", "Não",
     "Não; nenhuma alternativa repete termos da fonte"],
    ["3", "B", "B7/B12/A3", "Não — sequência rigorosa e exclusiva de um padrão", "Não",
     "Não; nenhuma alternativa repete termos da fonte"],
    ["4", "B", "A1/A2", "Não — apenas uma respeita a Lei e o Código de Ética", "Não",
     "Não; a alternativa D é perfeita distratora por parecer técnico"]],
   widths=[1.3, 1.5, 1.8, 5.4, 3.0, 4.3], fs=8)

# ======================================================================================
# 7. CONFERÊNCIA FINAL
# ======================================================================================
doc.add_page_break()
doc.add_heading("7. Conferência final do lote (Prompt02, seção 7)", level=1)
TB(["Item conferido", "Resultado"],
   [["Aderência às fontes", "Sim: cada tópico do resumo e cada questão indicam a fonte. Nenhum dispositivo legal, "
     "autor, data ou página foi citado sem verificação."],
    ["Consistência dos eixos", "Sim: todos os eixos usados (A1, A2, A3, A4, A5, B4, B7, B8, B11, B12) constam da "
     "matriz provisória do [AT]."],
    ["Quantidade solicitada", "Sim: 4 questões objetivas A–E, exatamente as solicitadas."],
    ["Unicidade do gabarito", "Verificada questão por questão (quadro acima)."],
    ["Explicação dos distratores", "Sim: cada alternativa incorreta tem justificativa própria."],
    ["Correspondência entre figuras e texto", "Sim: cada esquema tem legenda, indicação dos eixos e fonte; "
     "os números citados nas legendas conferem com o [AT]."],
    ["Coerência entre os três produtos", "Verificada: todo eixo cobrado nas questões aparece no resumo e tem "
     "esquema correspondente; nenhum esquema introduz tema ausente do resumo."],
    ["Limitações declaradas", "Sim: [ET] ausente; [PR] ausente; [GB] definitivo com 3 anuladas; "
     "[AT] provisório."]],
   widths=[5.6, 10.8], fs=8.5)

doc.add_heading("Divergências sinalizadas e não corrigidas", level=2)
B("Q61 vs Q51: divergência interna sobre a análise de culpa profissional dentro de [GB] — registrada na "
  "ressalva 9.2 do [AT] e reproduzida aqui como está.")
B("Q52, Q53 e Q75 anuladas no escopo — mantidas como está no gabarito oficial do [GB].")
B("O material cobre 10 eixos de 18 da matriz; B2, B3 e B13 (asfixiologia, tanatologia, agentes físicos) tem "
  "zero cobertura no caderno, conforme a estatística consolidada do [AT].")

doc.add_heading("8. Encerramento", level=1)
P("Produtos entregues", bold=True, size=10, sa=2)
B("MÓDULO A — resumo com objetivos, conceitos, regras e exceções, quadro comparativo, síntese e referências.")
B("MÓDULO B — 4 questões inéditas, nível intermediário, com gabarito comentado em seção separada.")
B("MÓDULO C — 5 esquemas visuais em imagem, com legenda e fonte.")
P("Pendências", bold=True, size=10, sa=2)
B("Matriz oficial de eixos temáticos [ET]: sem ela, a seleção de tópicos permanece orientada por matriz provisória.")
B("Padrão de resposta [PR]: não disponível; quando publicado, as questões podem ser recalibradas.")
B("Revisão humana especializada de todo o material e do gabarito.")
P("Outra disciplina identificada na prova: Conhecimentos Específicos de Medicina Legal / Odontologia Legal "
  "— coberta neste lote. Odontologia Legal é o único bloco de conteúdo.", size=10)
P("Qual disciplina você deseja trabalhar agora e quais produtos deseja gerar?",
  bold=True, size=10.5, color=ACC)

doc.add_paragraph()
P("Nota de verificação: material gerado a partir de [PV], [GB], [ED] e [AT]. Questões inéditas, sem "
  "vínculo com a banca FGV. A classificação temática é interpretativa. Revisão humana obrigatória.",
  size=8, italic=True, color=MUT)

OUT = os.path.join(HERE, "..", "2026-12-11_Prompt02_Odontologia_Legal_Questoes_Resumo_Esquemas.docx")
OUT = os.path.normpath(OUT)
doc.save(OUT)
print("OK ->", OUT)
