# -*- coding: utf-8 -*-
"""Fonte única de dados da prova UNICAMP/FUNCAMP 2026 — Médico Legista.
Extraído programaticamente de analise_unicamp_2026.py para reuso pelo material do Prompt02.
Matriz de eixos PROVISÓRIA (o documento [ET] não existe no Drive)."""
from collections import OrderedDict

AXES = OrderedDict([
    ("A1", "SUS: princípios, diretrizes e base constitucional/legal"),
    ("A2", "Políticas e programas nacionais de saúde (PNAB, PNPS, PNVS, Cuidados Paliativos, Atenção Domiciliar)"),
    ("A3", "Vigilância em saúde e comunicação de risco"),
    ("A4", "Controle social e participação (conferências e conselhos de saúde)"),
    ("A5", "Participação da iniciativa privada e financiamento do SUS"),
    ("B1", "Documentos médico-legais, laudo e limites técnicos da conclusão"),
    ("B2", "Perícia, peritos e auxiliares da justiça"),
    ("B3", "Imputabilidade e perícia psiquiátrica forense"),
    ("B4", "Tanatologia, fenômenos cadavéricos e cronotanatognose"),
    ("B5", "Energias vulnerantes mecânicas (contundente, cortante, perfurante, cortocontundente, perfurocontundente)"),
    ("B6", "Asfixiologia forense"),
    ("B7", "Identificação humana (papiloscopia, odontologia legal, DNA, antropologia forense, DVI)"),
    ("B8", "Sexologia forense e violência sexual"),
    ("B9", "Lesões corporais: classificação médico-legal e jurídica"),
    ("B10", "Toxicologia forense e capacidade psicomotora (álcool)"),
    ("B11", "Nexo causal e dinâmica do evento"),
    ("B12", "Vestígios, cadeia de custódia e exames complementares"),
    ("B13", "Energias vulnerantes não mecânicas (térmica e elétrica)"),
])

# --------------------------------------------------------------------------------------
# 2. DADOS DAS QUESTÕES
#    n, tipo, gabarito, eixos do enunciado (principal primeiro), alternativas
# --------------------------------------------------------------------------------------
def q(n, principal, sec, alt, obs="", tipo="Objetiva"):
    return {"n": n, "tipo": tipo, "principal": principal, "sec": sec,
            "alt": alt, "obs": obs}


QUESTIONS = [
    # ---------------- CONHECIMENTOS GERAIS: SAÚDE COLETIVA / SUS (1-10) ----------------
    q(1, "A1", ["A2"], {
        "A": (["A1", "A2"], "resolução apenas na atenção primária e integração política: confunde diretrizes e extrapola o texto legal"),
        "B": (["A1"], "enumera princípios, mas admite privilégio a profissionais de saúde"),
        "C": (["A1", "A3"], "proteção integral e identificação de maus-tratos: princípio legal com interface de vigilância"),
        "D": (["A1"], "centralização político-administrativa contraria a descentralização"),
        "E": (["A1", "A4"], "divulgação de informações e direito à informação do usuário [GB]"),
    }),
    q(2, "A1", ["A5"], {
        "A": (["A1"], "diretrizes elencadas incorretamente (equidade no lugar de integralidade)"),
        "B": (["A1", "A5"], "participação privada complementar: redação imprecisa quanto ao instrumento"),
        "C": (["A1", "A5"], "vedação de recursos a instituições privadas com fins lucrativos"),
        "D": (["A1"], "competência do SUS para ordenar a formação de recursos humanos [GB]"),
        "E": (["A1", "A5"], "regulamentação e fiscalização: atribuição correta, redação que não corresponde ao dispositivo"),
    }),
    q(3, "A4", ["A2"], {
        "A": (["A4"], "conferência reúne-se a cada quatro anos, não anualmente"),
        "B": (["A4"], "caráter permanente e deliberativo é do Conselho de Saúde"),
        "C": (["A4"], "convocação ordinária pelo Poder Executivo [GB]"),
        "D": (["A4"], "controle da execução da política é atribuição do Conselho"),
        "E": (["A4"], "não há homologação ministerial das decisões da conferência"),
    }),
    q(4, "A2", [], {
        "A": (["A2"], "combinação parcial (I e III)"),
        "B": (["A2"], "combinação parcial (II e IV)"),
        "C": (["A2"], "combinação parcial (I, III e IV)"),
        "D": (["A2"], "combinação parcial (II e III)"),
        "E": (["A2"], "todos os princípios listados integram a PNPS [GB]"),
    }, obs="Assertivas I-IV internas; alternativas são combinatórias dos itens."),
    q(5, "A3", [], {
        "A": (["A3"], "sequência 1-2-3 correta [GB]"),
        "B": (["A3"], "inverte a associação das colunas"),
        "C": (["A3"], "inverte a associação das colunas"),
        "D": (["A3"], "inverte a associação das colunas"),
        "E": (["A3"], "inverte a associação das colunas"),
    }, obs="Questão de associação de colunas; extração deslocou os parênteses — conferir no PDF."),
    q(6, "A2", ["A1"], {
        "A": (["A1"], "universalidade: trata de acesso, não do conjunto de ações do caso"),
        "B": (["A1"], "equidade: tratamento conforme necessidade"),
        "C": (["A1", "A2"], "integralidade: promoção, prevenção, cura e reabilitação no caso [GB]"),
        "D": (["A1", "A2"], "coordenação do cuidado: atributo da atenção básica, não o foco"),
        "E": (["A1", "A2"], "cuidado centrado na pessoa: atributo, não o princípio cobrado"),
    }),
    q(7, "A3", [], {
        "A": (["A3"], "descreve comunicação de risco em geral, não o alerta"),
        "B": (["A3"], "define situação de emergência em saúde pública"),
        "C": (["A3"], "descreve transparência da comunicação de risco"),
        "D": (["A3"], "mudança imediata de comportamentos e medidas coletivas [GB]"),
        "E": (["A3"], "boletim epidemiológico como veículo primordial"),
    }, obs="Gabarito oficial D; redação do item aproxima-se da definição de alerta — verificar recurso."),
    q(8, "A1", ["A2"], {
        "A": (["A1", "A2"], "cuidado centrado na pessoa: atributo da atenção básica"),
        "B": (["A1"], "equidade"),
        "C": (["A1", "A2"], "integralidade"),
        "D": (["A1"], "universalidade: acesso sem barreiras, inclusive a estrangeiros [GB]"),
        "E": (["A1", "A2"], "coordenação do cuidado"),
    }),
    q(9, "A2", [], {
        "A": (["A2"], "combinação parcial (I e III)"),
        "B": (["A2"], "combinação parcial (II e IV)"),
        "C": (["A2"], "combinação parcial (I, III e IV)"),
        "D": (["A2"], "combinação parcial (II e III)"),
        "E": (["A2"], "os quatro itens integram os princípios da política [GB]"),
    }, obs="Assertivas I-IV internas; alternativas combinatórias."),
    q(10, "A2", [], {
        "A": (["A2"], "modalidades incompatíveis com os três casos"),
        "B": (["A2"], "modalidades incompatíveis com os três casos"),
        "C": (["A2"], "modalidades incompatíveis com os três casos"),
        "D": (["A2"], "AD 3, AD 3 e AD 2 para os casos 1, 2 e 3 [GB]"),
        "E": (["A2"], "modalidades incompatíveis com os três casos"),
    }, obs="Itens numerados 1-3; alternativas combinam modalidades de atenção domiciliar."),

    # ---------------- CONHECIMENTOS ESPECÍFICOS: MEDICINA LEGAL (11-40) ----------------
    q(11, "B1", [], {
        "A": (["B1"], "atestado: afirmação sobre estado de saúde, sem exame pericial"),
        "B": (["B1"], "declaração: registro sumário de fato"),
        "C": (["B1"], "laudo: descrição, resposta a quesitos e conclusão técnico-científica [GB]"),
        "D": (["B1"], "parecer: opinião técnico-científica sobre matéria, sem corpo de delito"),
        "E": (["B1"], "relatório: exposição minuciosa, não é o documento pericial típico"),
    }),
    q(12, "B3", ["B1"], {
        "A": (["B3", "B1"], "conclui pela imputabilidade: juízo jurídico fora da competência pericial"),
        "B": (["B3"], "considera o diagnóstico irrelevante: afasta a repercussão forense"),
        "C": (["B3", "B1"], "descreve, avalia retrospectivamente e fornece elementos sem substituir o juízo penal [GB]"),
        "D": (["B3"], "prioriza o estado atual em detrimento da reconstrução ao tempo do fato"),
        "E": (["B3"], "admite semi-imputabilidade sem base nos achados"),
    }),
    q(13, "B3", [], {
        "A": (["B3"], "periculosidade: objeto de avaliação distinta"),
        "B": (["B3"], "capacidade laborativa: perícia previdenciária"),
        "C": (["B3"], "imputabilidade penal [GB]"),
        "D": (["B3"], "capacidade civil: interdição"),
        "E": (["B3"], "personalidade: avaliação autônoma"),
    }),
    q(14, "B2", [], {
        "A": (["B2"], "assistente técnico: indicado pela parte"),
        "B": (["B2"], "consultor judicial: auxiliar eventual do juízo"),
        "C": (["B2"], "perito ad hoc: designado para ato pericial específico [GB]"),
        "D": (["B2"], "perito oficial: integrante do quadro permanente"),
        "E": (["B2"], "categoria inexistente na legislação processual"),
    }),
    q(15, "B1", ["B11"], {
        "A": (["B1", "B11"], "subordina a conclusão à hipótese investigativa"),
        "B": (["B1"], "veda a correlação entre narrativa e achados, contrariando o método"),
        "C": (["B1"], "restringe-se aos achados objetivos"),
        "D": (["B1"], "remete à autoridade a análise de compatibilidade"),
        "E": (["B1", "B11"], "análise crítica integrada, sem subordinação à hipótese da investigação [GB]"),
    }),
    q(16, "B7", [], {
        "A": (["B7"], "idade aparente: parâmetro inespecífico"),
        "B": (["B7"], "reconhecimento por familiares: método não científico"),
        "C": (["B7"], "estatura: componente do perfil biológico, não identificador primário"),
        "D": (["B7"], "papiloscopia: identificador primário [GB]"),
        "E": (["B7"], "cor dos cabelos: sinal secundário"),
    }),
    q(17, "B7", [], {
        "A": (["B7"], "atribui ao perfil biológico o estabelecimento da identidade"),
        "B": (["B7"], "restringe o universo de possibilidades e orienta comparações individualizadoras [GB]"),
        "C": (["B7"], "quatro parâmetros concordantes não individualizam"),
        "D": (["B7"], "estatura associada ao sexo não individualiza"),
        "E": (["B7"], "compatibilidade antropológica não é identificação positiva"),
    }),
    q(18, "B7", [], {
        "A": (["B7"], "grupo sanguíneo: baixo poder individualizador"),
        "B": (["B7"], "cor dos olhos: sinal secundário"),
        "C": (["B7"], "perfil genético por DNA: elevada confiabilidade [GB]"),
        "D": (["B7"], "peso estimado: irrelevante para identificação"),
        "E": (["B7"], "tatuagens: elemento circunstancial"),
    }),
    q(19, "B1", ["B12"], {
        "A": (["B1", "B12"], "laudo elaborado após reunir os elementos técnicos necessários [GB]"),
        "B": (["B1"], "concluir antes dos exames complementares"),
        "C": (["B1"], "conclusão baseada apenas em hipótese diagnóstica"),
        "D": (["B1"], "condiciona o laudo a autorização da família"),
        "E": (["B1"], "conclusão baseada apenas em informações policiais"),
    }),
    q(20, "B11", ["B1"], {
        "A": (["B11", "B1"], "reconhece a natureza culposa: juízo jurídico indevido"),
        "B": (["B11", "B1"], "caracteriza homicídio culposo"),
        "C": (["B11", "B1"], "causa médica da morte e nexo, sem qualificar juridicamente a conduta [GB]"),
        "D": (["B11", "B1"], "classifica o evento como morte acidental"),
        "E": (["B11", "B1"], "restringe-se à causa anatômica e omite o nexo"),
    }),
    q(21, "B6", [], {
        "A": (["B6"], "esganadura: ação manual, sem laço"),
        "B": (["B6"], "estrangulamento: sulco tipicamente horizontal e completo"),
        "C": (["B6"], "sufocação direta: oclusão das vias aéreas"),
        "D": (["B6"], "enforcamento: sulco oblíquo e ascendente [GB]"),
        "E": (["B6"], "compressão torácica: outro mecanismo asfíxico"),
    }),
    q(22, "B10", ["B1"], {
        "A": (["B10", "B1"], "condiciona a conclusão à alcoolemia quantitativa"),
        "B": (["B10"], "trata a recusa ao etilômetro como prova suficiente"),
        "C": (["B10", "B1"], "avaliação conjunta dos sinais clínicos e diagnósticos diferenciais [GB]"),
        "D": (["B10"], "prioriza isoladamente os sinais neurológicos"),
        "E": (["B10", "B1"], "renuncia à conclusão técnica e transfere a análise à autoridade"),
    }),
    q(23, "B4", [], {
        "A": (["B4"], "rigidez como fenômeno de maior precisão cronológica"),
        "B": (["B4"], "análise integrada dos fenômenos, do ambiente e do cadáver [GB]"),
        "C": (["B4"], "fenômeno mais avançado como limite mínimo do IPM"),
        "D": (["B4"], "temperatura como parâmetro prioritário"),
        "E": (["B4"], "último avistamento como marco inicial"),
    }),
    q(24, "B1", [], {
        "A": (["B1", "B11"], "mantém a conclusão sem encadeamento técnico demonstrado"),
        "B": (["B1"], "supõe que o detalhamento morfológico dispensa o raciocínio"),
        "C": (["B1"], "fundamentação com correlação lógica e explicitação do raciocínio pericial [GB]"),
        "D": (["B1", "B11"], "vincula a conclusão à dinâmica apresentada pela investigação"),
        "E": (["B1"], "restringe a conclusão aos achados objetivos da necropsia"),
    }),
    q(25, "B5", [], {
        "A": (["B5"], "confunde equimose com hematoma (coleção sanguínea)"),
        "B": (["B5"], "equimose por infiltração de sangue extravasado [GB]"),
        "C": (["B5", "B4"], "confunde livor (fenômeno cadavérico) com equimose"),
        "D": (["B5"], "integridade da pele não exclui ação contundente"),
        "E": (["B5", "B4"], "a coloração não permite datar isoladamente o trauma"),
    }),
    q(26, "B5", [], {
        "A": (["B5"], "cortante (I), contundente (II) e entrada perfurocontundente (III) [GB]"),
        "B": (["B5"], "inverte mecanismos e promete individualização do instrumento"),
        "C": (["B5"], "inverte os mecanismos das lesões"),
        "D": (["B5"], "atribui individualização impossível pela morfologia"),
        "E": (["B5"], "a morfologia permite classificação sem o instrumento"),
    }, obs="Assertivas I-III descrevem lesões; alternativas interpretam os mecanismos."),
    q(27, "B5", [], {
        "A": (["B5"], "individualiza o objeto específico causador"),
        "B": (["B5"], "escoriações por ação contundente tangencial e sentido do deslizamento [GB]"),
        "C": (["B5"], "classifica como incisas sem ação do gume"),
        "D": (["B5"], "prevê ação perfurante repetida"),
        "E": (["B5"], "nega valor interpretativo às escoriações"),
    }),
    q(28, "B8", ["B1"], {
        "A": (["B8", "B1"], "ausência de lesão genital exclui a violência sexual"),
        "B": (["B8", "B1"], "confirma a violência com base exclusiva no relato"),
        "C": (["B8", "B1"], "descreve achados e delimita o alcance da ausência de lesões [GB]"),
        "D": (["B8", "B1"], "deixa de responder aos quesitos até definição de autoria"),
        "E": (["B8", "B1"], "afirma conjunção carnal pela ausência de lesões incompatíveis"),
    }),
    q(29, "B7", [], {
        "A": (["B7"], "prioriza o reconhecimento visual por familiares"),
        "B": (["B7"], "comparação ante mortem e post mortem com métodos primários disponíveis [GB]"),
        "C": (["B7"], "impõe o DNA como primeiro método"),
        "D": (["B7"], "identificação positiva apenas pelo perfil biológico"),
        "E": (["B7"], "elementos circunstanciais como suficientes para identificação"),
    }),
    q(30, "B8", ["B1"], {
        "A": (["B8", "B1"], "descreve, interpreta e responde aos quesitos nos limites dos achados [GB]"),
        "B": (["B8", "B1"], "afirma a ocorrência do crime a partir do relato"),
        "C": (["B8", "B1"], "identifica o autor pelas características das lesões"),
        "D": (["B8", "B1"], "estabelece a tipificação penal definitiva"),
        "E": (["B8", "B1"], "determina a responsabilidade criminal do investigado"),
    }),
    q(31, "B4", [], {
        "A": (["B4"], "período cromático inicial, sem produção gasosa"),
        "B": (["B4"], "período enfisematoso, por acúmulo de gases [GB]"),
        "C": (["B4"], "liquefação avançada das partes moles"),
        "D": (["B4"], "transformação conservadora por adipocera"),
        "E": (["B4"], "transformação conservadora por mumificação"),
    }),
    q(32, "B4", [], {
        "A": (["B4"], "ausência de putrefação como limite máximo do IPM"),
        "B": (["B4"], "temperatura como medida qualitativa prevalente"),
        "C": (["B4"], "análise integrada dos fenômenos e confronto com as circunstâncias [GB]"),
        "D": (["B4"], "livores fixos e rigidez dispensam os demais parâmetros"),
        "E": (["B4"], "último avistamento como marco cronológico principal"),
    }),
    q(33, "B5", [], {
        "A": (["B5"], "cortante: exige gume, incompatível com atrito"),
        "B": (["B5"], "perfurante: solução puntiforme"),
        "C": (["B5"], "contundente: atrito contra superfície áspera [GB]"),
        "D": (["B5"], "perfurocortante: associa gume e ponta"),
        "E": (["B5"], "cortocontundente: instrumento de borda e peso"),
    }),
    q(34, "B5", ["B4", "B12"], {
        "A": (["B5", "B4"], "prioriza a infiltração hemorrágica isoladamente"),
        "B": (["B5", "B4", "B12"], "integra morfologia, vitalidade, decomposição e fauna, com limitações explícitas [GB]"),
        "C": (["B5", "B4"], "prioriza a distribuição anatômica"),
        "D": (["B5", "B4"], "interpreta primeiro as alterações mais evidentes"),
        "E": (["B5", "B4"], "prioriza achados preservados da decomposição"),
    }),
    q(35, "B9", ["B5"], {
        "A": (["B9"], "lesão leve: sem as consequências do art. 129, § 1º"),
        "B": (["B9"], "lesão culposa: qualifica a conduta, não a gravidade"),
        "C": (["B9"], "lesão grave: fratura de membro [GB]"),
        "D": (["B9"], "lesão gravíssima: debilidade permanente ou perigo de vida"),
        "E": (["B9"], "lesão seguida de morte: resultado morte"),
    }),
    q(36, "B4", [], {
        "A": (["B4"], "rigidez não identifica o cadáver"),
        "B": (["B4"], "estimativa do tempo decorrido desde a morte [GB]"),
        "C": (["B4"], "rigidez não define a causa jurídica da morte"),
        "D": (["B4"], "rigidez não identifica o instrumento"),
        "E": (["B4"], "rigidez não determina grupo sanguíneo"),
    }),
    q(37, "B11", ["B1"], {
        "A": (["B11", "B1"], "indica dolo ou culpa a partir dos achados"),
        "B": (["B11", "B1"], "expõe achados e compatibilidades sem juízo penal da conduta [GB]"),
        "C": (["B1"], "restringe-se à causa médica da morte"),
        "D": (["B11", "B1"], "indica correspondência com dolo ou culpa"),
        "E": (["B1"], "exige certeza pericial e veda conclusões por compatibilidade"),
    }),
    q(38, "B6", [], {
        "A": (["B6"], "enforcamento: sulco oblíquo e ascendente"),
        "B": (["B6"], "estrangulamento por laço: sulco horizontal e completo [GB]"),
        "C": (["B6"], "esganadura: ação manual"),
        "D": (["B6"], "sufocação direta"),
        "E": (["B6"], "compressão toracoabdominal"),
    }),
    q(39, "B7", [], {
        "A": (["B7"], "aguardar o resultado genético conclusivo"),
        "B": (["B7"], "prioriza a odontologia sobre a papiloscopia"),
        "C": (["B7"], "fundamenta nos métodos primários concordantes e documentados [GB]"),
        "D": (["B7"], "considera provisória a identificação obtida"),
        "E": (["B7"], "repetir a genética e suspender a reconciliação dos dados"),
    }),
    q(40, "B5", [], {
        "A": (["B5"], "cortante: bordas regulares e sem pontes"),
        "B": (["B5"], "perfurante: solução puntiforme"),
        "C": (["B5"], "contundente: bordas irregulares, escoriações e pontes [GB]"),
        "D": (["B5"], "perfurocortante: associa gume e ponta"),
        "E": (["B5"], "cortocontundente: instrumento de borda e peso"),
    }),

    # ---------------- PROVA DISSERTATIVA (S1-S3) ----------------
    q("S1", "B1", ["B4", "B6", "B5", "B12", "B11"], {
        "I": (["B4", "B6", "B5"], "aspectos a investigar na necropsia: fenômenos cadavéricos, lesões cervicais e lesões de defesa"),
        "II": (["B12"], "exames complementares a realizar e a solicitar a outras áreas técnicas"),
        "III": (["B12"], "identificação, coleta, preservação, acondicionamento e encaminhamento de vestígios"),
        "IV": (["B1", "B11"], "limites da conclusão pericial diante de hipóteses (feminicídio e intenção homicida)"),
    }, tipo="Discursiva",
       obs="Sem [PR]: padrão de resposta não fornecido. Sem letra de gabarito."),
    q("S2", "B13", ["B5", "B12", "B1", "B11", "B4"], {
        "I": (["B11"], "elementos circunstanciais relevantes para a interpretação médico-legal"),
        "II": (["B5", "B13"], "aspectos a pesquisar nos exames externo e interno; lesões elétricas, térmicas e da queda"),
        "III": (["B12"], "exames complementares e solicitações a outros profissionais e áreas técnicas"),
        "IV": (["B12"], "cuidados com identificação, documentação, coleta, preservação e encaminhamento de vestígios"),
        "V": (["B11", "B4"], "critérios para causa médica da morte e participação dos mecanismos na cadeia causal"),
    }, tipo="Discursiva",
       obs="Sem [PR]: padrão de resposta não fornecido. Sem letra de gabarito."),
    q("S3", "B7", ["B13", "B4", "B12", "B1", "B11"], {
        "I": (["B12"], "organização e sistematização do exame em contexto de múltiplas vítimas"),
        "II": (["B7"], "procedimentos de identificação humana (DVI, odontologia, DNA, papiloscopia)"),
        "III": (["B5", "B13", "B4"], "achados dos exames externo e interno; trauma versus térmica e vitalidade"),
        "IV": (["B13"], "elementos médico-legais da exposição ao incêndio"),
        "V": (["B12"], "exames complementares e solicitações a outras áreas especializadas"),
        "VI": (["B12"], "seleção, coleta, documentação, preservação e encaminhamento de vestígios"),
        "VII": (["B7", "B11"], "integração dos achados: identidade, causa médica e participação dos mecanismos"),
    }, tipo="Discursiva",
       obs="Sem [PR]: padrão de resposta não fornecido. Sem letra de gabarito."),
]

GABARITO = {1:"E",2:"D",3:"C",4:"E",5:"A",6:"C",7:"D",8:"D",9:"E",10:"D",
            11:"B",12:"C",13:"C",14:"B",15:"E",16:"D",17:"B",18:"C",19:"A",20:"C",
            21:"D",22:"C",23:"B",24:"C",25:"B",26:"A",27:"B",28:"C",29:"B",30:"A",
            31:"B",32:"C",33:"C",34:"B",35:"C",36:"B",37:"B",38:"B",39:"C",40:"C"}

for _q in QUESTIONS:
    if _q["tipo"] == "Objetiva":
        _q["gab"] = GABARITO[_q["n"]]
    else:
        _q["gab"] = None


# --------------------------------------------------------------------------------------
# CORREÇÕES PÓS-AUDITORIA (reconferência do [AT] contra [PV]/[GB] em 11/12/2026)
# --------------------------------------------------------------------------------------
# Q35 — alternativa D: a justificativa anterior ("debilidade permanente ou perigo de vida")
# descrevia, na verdade, o caput do art. 129, § 1º (lesão grave). A gravíssima (§ 2º) é
# definida por resultado: incapacidade permanente para o trabalho, enfermidade incurável,
# perda ou inutilização de membro/sentido/função, deformidade permanente e aborto.
CORRECOES_Q35 = {
    "D": (["B9"],
          "lesão gravíssima: exige resultado do art. 129, § 2º — incapacidade permanente para o "
          "trabalho, enfermidade incurável, perda ou inutilização de membro, sentido ou função, "
          "deformidade permanente ou aborto"),
    "A": (["B9"],
          "lesão leve: residual do art. 129, caput, quando não incide nenhuma qualificadora"),
}
