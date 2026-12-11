# -*- coding: utf-8 -*-
"""
Fonte única da análise temática — Pasta de Ordem II (2026-FGV-PCPI / Odontolegista).

[ET] não foi localizado no Drive. A matriz abaixo é PROVISÓRIA, derivada do conteúdo
programático do [ED] (Anexo I, cargo Perito Odontolegista) e dos assuntos efetivamente
cobrados em [PV]. Não é matriz oficial.
"""

AXES = {
    "A1": ("Base legal e atribuições profissionais",
           "Lei nº 5.081/1966; exercício profissional; prescrição; atestação; limites do ofício."),
    "A2": ("Ética e publicidade profissionais",
           "Código de Ética Odontológica; sigilo; relação entre colegas; divulgação."),
    "A3": ("Documentos e registros odontolegais",
           "Prontuário, atestado, laudo, parecer; guarda, cópia e cadeia de custódia documental."),
    "A4": ("Perícia odontológica nos foros e limites do perito",
           "Foros civil, penal, trabalhista e administrativo; nexo; imparcialidade; o que o laudo pode afirmar."),
    "A5": ("Saúde do trabalhador e insalubridade",
           "Doença ocupacional; adicional de insalubridade; NR-15; ergonomia e biossegurança."),
    "B1": ("Traumatologia: energias mecânicas",
           "Instrumentos perfurantes, cortantes, contundentes, cortocontundentes, perfurocontundentes e "
           "perfurocortantes; entorse, luxação, fratura; equimose, hematoma e escoriação."),
    "B2": ("Asfixiologia",
           "Enforcamento, estrangulamento, esganadura, sufocação, soterramento, afogamento, confinamento."),
    "B3": ("Tanatologia, cronotanatognose e tafonomia",
           "Sinais de morte; lesões vitais e pós-mortais; alterações cadavéricas; estimativa do IPM."),
    "B4": ("Identificação humana: princípios e métodos",
           "Individualidade, imutabilidade, perenidade; métodos primários e secundários; identificação positiva."),
    "B5": ("Antropologia forense e estimativas",
           "Ossadas; estimativa de sexo, idade, estatura, fenótipo; exumação e valas comuns; desgaste dentário."),
    "B6": ("Reconstrução facial forense",
           "Técnica auxiliar; espessura de tecidos moles; variação por sexo, idade e ancestralidade."),
    "B7": ("Marcas de mordida e vestígios biológicos",
           "Documentação fotográfica, moldagem, coleta de saliva; comparação e cadeia de custódia do vestígio."),
    "B8": ("Dactiloscopia",
           "Princípios (perenidade, imutabilidade, variabilidade); tipos fundamentais; latentes; minúcias."),
    "B9": ("Desastres em massa e protocolos DVI",
           "Conceituação, planos de contingência, equipes multidisciplinares, identificação de vítimas."),
    "B10": ("Lesões corporais e avaliação do dano",
           "Art. 129 do CP; materialidade; traumatismo dentário; incapacidade, tempo de cura e sequela."),
    "B11": ("Radiologia e imagem na identificação",
           "Comparação radiográfica ante mortem × post mortem; tomografia; documentação por imagem."),
    "B12": ("Genética forense",
           "PCR; DNA; tecido pulpar; coleta e armazenamento de vestígios biológicos."),
    "B13": ("Agentes físicos não mecânicos",
           "Temperatura, eletricidade, pressão atmosférica, explosões, radiações."),
}

# itens: sigla -> (texto curto, eixos, justificativa)
# alts: letra -> (texto curto, eixos, justificativa/relação lógica)
ANALISE = {}

ANALISE[41] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["A1"], enun_s=["A3"],
    just_enun="O caso cobra a conduta do cirurgião-dentista diante de reação adversa a anestésico: "
              "deveres legais (A1) e registro documental do evento (A3).",
    itens={
        "I": ("Prestar primeiros socorros e comunicar o CRO.", ["A1"],
              "Dever profissional e comunicação ao Conselho — Lei nº 5.081/1966."),
        "II": ("Registrar o episódio no prontuário.", ["A3"],
               "Prontuário como documento do ato profissional."),
        "III": ("Suspender o atendimento da clínica por tempo indeterminado.", ["A1"],
                "Medida sem previsão legal e desproporcional ao caso."),
    },
    alts={
        "A": ("I, II e III", ["A1", "A3"], "Inclui o item III, incorreto por desproporcionalidade."),
        "B": ("I e II, apenas", ["A1", "A3"], "Itens corretos: socorro + registro. Resposta do [GB]."),
        "C": ("I e III, apenas", ["A1"], "Inclui III e exclui o registro, que é devido."),
        "D": ("II e III, apenas", ["A1", "A3"], "Inclui III e exclui o socorro imediato."),
        "E": ("I, apenas", ["A1"], "Exclui o registro no prontuário."),
    },
    gb="B", status_gb="Gabarito confirmado",
)

ANALISE[42] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["A1"], enun_s=[],
    just_enun="Discute o alcance da prescrição de medicamentos pelo cirurgião-dentista — atribuição legal (A1).",
    itens={
        "I": ("Amoxicilina 500 mg, 8/8 h, 7 dias.", ["A1"], "Antibioticoterapia no âmbito odontológico."),
        "II": ("Tramadol 50 mg, 8/8 h, 2 dias.", ["A1"], "Analgesia; o [GB] considera permitida."),
        "III": ("Dipirona 500 mg, IM, dose única.", ["A1"], "Analgesia de uso corrente."),
    },
    alts={
        "A": ("I, II e III", ["A1"], "Resposta do [GB]: as três prescrições no âmbito odontológico."),
        "B": ("I, apenas", ["A1"], "Restringe indevidamente o alcance da prescrição."),
        "C": ("I e II, apenas", ["A1"], "Exclui a analgesia simples, que é permitida."),
        "D": ("I e III, apenas", ["A1"], "Exclui o analgésico opioide."),
        "E": ("III, apenas", ["A1"], "Reduz a atribuição a um único fármaco."),
    },
    gb="A", status_gb="Gabarito confirmado",
)

ANALISE[43] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["A1"], enun_s=["A5"],
    just_enun="Atendimento odontológico extramuros com equipamento portátil: o que a lei permite (A1), "
              "com exigência de higiene e segurança (A5).",
    itens={},
    alts={
        "A": ("Permitida, respeitadas higiene e segurança", ["A1", "A5"],
              "Resposta do [GB]: a lei não restringe o local, exige condições."),
        "B": ("Proibida fora de consultório particular", ["A1"], "Invenção de restrição inexistente."),
        "C": ("Autorizada só com permissão do diretor", ["A1"], "Cria condição não prevista."),
        "D": ("Ilegal sem médico supervisor", ["A1"], "Subordina a odontologia à medicina, sem base legal."),
        "E": ("Restrita a estética dental", ["A1"], "Reduz o objeto da profissão a um nicho."),
    },
    gb="A", status_gb="Gabarito confirmado",
)

ANALISE[44] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["A1"], enun_s=["A3"],
    just_enun="Emissão de atestado de afastamento: atribuição legal (A1) exercida por documento (A3).",
    itens={},
    alts={
        "A": ("Autorizado na sua área de atuação", ["A1", "A3"],
              "Resposta do [GB]: atestação integra as atribuições."),
        "B": ("Exige autorização prévia do empregador", ["A1"], "Subordina o ato profissional a terceiro."),
        "C": ("CID obrigatório", ["A3"], "Confunde obrigatoriedade com praxe; o CID não é requisito do atestado."),
        "D": ("Proibido afastamento acima de 48 h", ["A1"], "Cria limite numérico inexistente."),
        "E": ("Cópia obrigatória ao CRO", ["A3"], "Cria fluxo documental sem previsão."),
    },
    gb="A", status_gb="Gabarito confirmado",
)

ANALISE[45] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["A3"], enun_s=["A2"],
    just_enun="Entrega de prontuário odontológico: guarda e acesso ao documento (A3) e sigilo profissional (A2).",
    itens={
        "I": ("Cópia integral mediante pedido formal.", ["A3"], "Direito de acesso ao próprio prontuário."),
        "II": ("Dentista pode negar por sigilo.", ["A2", "A3"], "Sigilo não é oponível ao próprio paciente."),
        "III": ("Entrega só com autorização ou ordem judicial.", ["A3"], "Inverte a lógica do acesso."),
        "IV": ("Ajustar informações para proteger a imagem.", ["A2", "A3"], "Falsidade documental; infração ética."),
        "V": ("Só as radiografias.", ["A3"], "Fragmenta indevidamente o prontuário."),
    },
    alts={
        "A": ("I, II, III, IV e V", ["A2", "A3"], "Acata itens que restringem ou falseiam o documento."),
        "B": ("I e III, apenas", ["A3"], "Corretos I e III. Resposta do [GB]."),
        "C": ("I, II e III, apenas", ["A2", "A3"], "Inclui II, que nega acesso indevidamente."),
        "D": ("IV, apenas", ["A2", "A3"], "Valida a alteração de informações."),
        "E": ("I e V, apenas", ["A3"], "Inclui V, que fragmenta o prontuário."),
    },
    gb="B", status_gb="Gabarito confirmado",
)

ANALISE[46] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["A4"], enun_s=["A1"],
    just_enun="Exercício da função de perito judicial pelo cirurgião-dentista: foro e competência (A4), "
              "com base nas atribuições legais (A1).",
    itens={},
    alts={
        "A": ("Só com autorização formal do CRO", ["A4"], "Cria requisito inexistente."),
        "B": ("Pode atuar em casos odontológicos", ["A4", "A1"], "Resposta do [GB]."),
        "C": ("Limitado a parecer extrajudicial", ["A4"], "Nega a função pericial judicial."),
        "D": ("Exige especialização em Odontologia Legal", ["A4", "A1"], "Título não é condição de nomeação."),
        "E": ("Só assistente técnico", ["A4"], "Confunde as duas figuras."),
    },
    gb="B", status_gb="Gabarito confirmado",
)

ANALISE[47] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B1"], enun_s=[],
    just_enun="Conceito de lesão articular por distensão ligamentar sem perda de contato — traumatologia (B1).",
    itens={},
    alts={
        "A": ("Fratura", ["B1"], "Solução de continuidade óssea; não é o caso."),
        "B": ("Luxação", ["B1"], "Perda do contato articular."),
        "C": ("Entorse", ["B1"], "Resposta do [GB]: distensão sem perda de contato."),
        "D": ("Ruptura visceral", ["B1"], "Órgão interno, não articulação."),
        "E": ("Equimose", ["B1"], "Lesão cutânea por infiltração sanguínea."),
    },
    gb="C", status_gb="Gabarito confirmado",
)

ANALISE[48] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B1"], enun_s=[],
    just_enun="Definição de coleção sanguínea localizada — traumatologia (B1).",
    itens={},
    alts={
        "A": ("Equimose", ["B1"], "Infiltração difusa, não coleção."),
        "B": ("Escoriação", ["B1"], "Perda superficial de epiderme."),
        "C": ("Hematoma", ["B1"], "Resposta do [GB]: lago sanguíneo por rompimento vascular."),
        "D": ("Ruptura visceral", ["B1"], "Lesão de órgão interno."),
        "E": ("Luxação", ["B1"], "Lesão articular."),
    },
    gb="C", status_gb="Gabarito confirmado",
)

ANALISE[49] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["A3"], enun_s=["A1"],
    just_enun="Requisitos do atestado odontológico — documento (A3) produzido no exercício legal (A1).",
    itens={
        "I": ("Identificação do paciente.", ["A3"], "Elemento de individualização do documento."),
        "II": ("Finalidade do atestado.", ["A3"], "Delimita o alcance do ato."),
        "III": ("Repouso indicado em horas.", ["A3"], "Forma de expressão do prazo."),
        "IV": ("Local e data.", ["A3"], "Elemento formal de validade."),
        "V": ("Assinatura manuscrita ou digital.", ["A3"], "Autoria e autenticidade."),
    },
    alts={
        "A": ("I, II, III, IV e V", ["A3"], "Resposta do [GB]: todos os elementos são exigíveis."),
        "B": ("I e II, apenas", ["A3"], "Suprime requisitos formais."),
        "C": ("I, II e III, apenas", ["A3"], "Suprime local, data e assinatura."),
        "D": ("IV, apenas", ["A3"], "Isola um único requisito."),
        "E": ("I e IV, apenas", ["A3"], "Suprime finalidade, prazo e assinatura."),
    },
    gb="A", status_gb="Gabarito confirmado",
)

ANALISE[50] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["A4"], enun_s=["A3", "B10"],
    just_enun="Perícia em ação indenizatória por fratura de instrumento endodôntico: objeto e limites do laudo (A4), "
              "documentação (A3) e avaliação do dano (B10).",
    itens={
        "I": ("Determinar nexo causal entre ato e dano.", ["A4"], "Núcleo do objeto pericial."),
        "II": ("Laudo só em linguagem técnica, sem tradução.", ["A3", "A4"], "O laudo deve ser compreensível ao destinatário."),
        "III": ("Laudo auxilia a convicção do magistrado.", ["A4"], "Função da prova pericial."),
        "IV": ("Perito é sempre escolhido pela parte ré.", ["A4"], "Confunde perito com assistente técnico."),
        "V": ("Ausência de prontuário não interfere.", ["A3", "A4"], "Prontuário é elemento central de análise."),
    },
    alts={
        "A": ("I, II, III, IV e V", ["A3", "A4"], "Acata itens que contrariam o método pericial."),
        "B": ("I e III, apenas", ["A4"], "Corretos I e III. Resposta do [GB]."),
        "C": ("I, II e III, apenas", ["A3", "A4"], "Inclui II, que impõe hermetismo ao laudo."),
        "D": ("IV, apenas", ["A4"], "Erra a figura do perito."),
        "E": ("I e IV, apenas", ["A4"], "Inclui IV."),
    },
    gb="B", status_gb="Gabarito confirmado",
)

ANALISE[51] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["A4"], enun_s=["B10", "B1"],
    just_enun="Parestesia permanente após exodontia, com registro de lesão corporal culposa: finalidade da perícia (A4) "
              "e avaliação do dano e da sequela (B10), com substrato de lesão de nervo (B1).",
    itens={
        "I": ("Comprovar existência e extensão da lesão.", ["B10", "A4"], "Materialidade e extensão do dano."),
        "II": ("Identificar imperícia, negligência ou imprudência.", ["A4"], "Culpa profissional é matéria pericial."),
        "III": ("Perícia não precisa ser fundamentada.", ["A4"], "Fundamentação é requisito do laudo."),
        "IV": ("Perito atua para defender o réu.", ["A4"], "Perito é imparcial; defesa é do assistente."),
        "V": ("Descrever incapacidade, tempo de cura e sequela.", ["B10"], "Conteúdo típico da avaliação do dano."),
    },
    alts={
        "A": ("I, II, III, IV e V", ["A4", "B10"], "Acata III e IV, incompatíveis com a função."),
        "B": ("I e III, apenas", ["A4", "B10"], "Inclui III e exclui II e V."),
        "C": ("I, II e III, apenas", ["A4", "B10"], "Inclui III."),
        "D": ("IV, apenas", ["A4"], "Só item incorreto."),
        "E": ("I e V, apenas", ["A4", "B10"], "Corretos I e V. Resposta do [GB]."),
    },
    gb="E", status_gb="Gabarito confirmado",
)

ANALISE[52] = dict(
    tipo="Objetiva — assertivas combinatórias", status="ANULADA",
    enun_p=["A4"], enun_s=["A5", "A3"],
    just_enun="Perícia em ação trabalhista por doença ocupacional em técnico de prótese: atuação pericial (A4), "
              "nexo ocupacional e incapacidade (A5), subsídio documental (A3).",
    itens={
        "I": ("Verificar nexo entre atividade e doença.", ["A4", "A5"], "Nexo ocupacional é objeto da perícia."),
        "II": ("Perícia avalia só o ambiente físico.", ["A5"], "Exame do trabalhador é indispensável."),
        "III": ("Descrever incapacidade e limitações.", ["A4", "A5"], "Consequência típica do nexo."),
        "IV": ("Presença de assistentes técnicos é obrigatória.", ["A4"], "Facultativa, não obrigatória."),
        "V": ("Usar prontuários e relatórios como subsídio.", ["A3", "A4"], "Subsídio documental legítimo."),
    },
    alts={
        "A": ("I, II, III, IV e V", ["A3", "A4", "A5"], "Acata II e IV."),
        "B": ("I e III, apenas", ["A4", "A5"], "Combinação I + III."),
        "C": ("I, II e III, apenas", ["A4", "A5"], "Inclui II."),
        "D": ("IV, apenas", ["A4"], "Item incorreto isolado."),
        "E": ("I e V, apenas", ["A3", "A4", "A5"], "Combinação I + V."),
    },
    gb="*", status_gb="ANULADA — sem alternativa correta oficial",
)

ANALISE[53] = dict(
    tipo="Objetiva — assertivas combinatórias", status="ANULADA",
    enun_p=["A4"], enun_s=["A2", "A3"],
    just_enun="Perícia em processo administrativo disciplinar por remoção de dente errado: atuação pericial (A4), "
              "infração ética (A2) e laudo sigiloso (A3).",
    itens={
        "I": ("Esclarecer erro técnico ou conduta antiética.", ["A2", "A4"], "Objeto híbrido técnico-ético."),
        "II": ("Laudo sigiloso e técnico.", ["A3", "A2"], "Sigilo e tecnicidade do documento."),
        "III": ("Perito servidor da mesma unidade, obrigatoriamente.", ["A4"], "Requisito inexistente."),
        "IV": ("Perícia substitui o julgamento administrativo.", ["A4"], "Perícia instrui; não julga."),
        "V": ("Laudo subsidia decisão administrativa e ética.", ["A2", "A4"], "Função probatória."),
    },
    alts={
        "A": ("I, II, III, IV e V", ["A2", "A3", "A4"], "Acata III e IV."),
        "B": ("I e III, apenas", ["A2", "A4"], "Inclui III."),
        "C": ("I, II e III, apenas", ["A2", "A3", "A4"], "Inclui III."),
        "D": ("IV, apenas", ["A4"], "Item incorreto isolado."),
        "E": ("I e V, apenas", ["A2", "A4"], "Combinação I + V."),
    },
    gb="*", status_gb="ANULADA — sem alternativa correta oficial",
)

ANALISE[54] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["A4"], enun_s=["B10", "A3"],
    just_enun="Prótese total com alegado dano estético e funcional: objeto e limites da perícia (A4), avaliação do dano (B10) "
              "e documentação por imagem (A3).",
    itens={
        "I": ("Descrever condições estéticas e funcionais.", ["A3", "B10"], "Descrição técnica do dano."),
        "II": ("Fotografias comparativas são importantes.", ["A3"], "Prova documental de suporte."),
        "III": ("Perícia só com documentos escritos.", ["A3"], "Exame direto é possível e devido."),
        "IV": ("Perito pode opinar sobre valor da indenização.", ["A4"], "Valoração econômica é do juízo."),
        "V": ("Avaliar nexo entre tratamento e dano.", ["A4", "B10"], "Núcleo da perícia."),
    },
    alts={
        "A": ("I, II, III, IV e V", ["A3", "A4", "B10"], "Acata III e IV."),
        "B": ("I e III, apenas", ["A3", "B10"], "Inclui III."),
        "C": ("I, II e III, apenas", ["A3", "A4", "B10"], "Inclui III."),
        "D": ("IV, apenas", ["A4"], "Item incorreto isolado."),
        "E": ("I e V, apenas", ["A3", "A4", "B10"], "Corretos I e V. Resposta do [GB]."),
    },
    gb="E", status_gb="Gabarito confirmado",
)

ANALISE[55] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["B4"], enun_s=["B11", "A4"],
    just_enun="Identificação de carbonizados por odontologia: método primário (B4) com apoio de imagem (B11) "
              "e aceitação do laudo na esfera penal (A4).",
    itens={
        "I": ("Comparar radiografias ante mortem e post mortem.", ["B4", "B11"], "Comparação AM × PM."),
        "II": ("Identificação odontológica é método primário.", ["B4"], "Individualiza; é primário."),
        "III": ("Laudo odontológico não é aceito no penal.", ["A4"], "Falso: é prova técnica como outra qualquer."),
        "IV": ("Descartar anamnese e fichas clínicas.", ["B4"], "Fichas são a base da comparação."),
        "V": ("Odontologia legal só atua no cível.", ["A4"], "Atua também no penal, trabalhista e administrativo."),
    },
    alts={
        "A": ("I, II, III, IV e V", ["A4", "B4", "B11"], "Acata III, IV e V."),
        "B": ("I, IV e V, apenas", ["A4", "B4", "B11"], "Inclui IV e V."),
        "C": ("I, II e III, apenas", ["A4", "B4", "B11"], "Inclui III."),
        "D": ("I e II, apenas", ["B4", "B11"], "Corretos I e II. Resposta do [GB]."),
        "E": ("I, II, IV e V, apenas", ["A4", "B4", "B11"], "Inclui IV e V."),
    },
    gb="D", status_gb="Gabarito confirmado",
)

ANALISE[56] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["A5"], enun_s=["A4"],
    just_enun="Insalubridade em consultório: análise de agentes e norma técnica (A5), com delimitação do que a perícia "
              "e o juízo fazem (A4).",
    itens={
        "I": ("Analisar exposição a agentes biológicos e químicos.", ["A5"], "Objeto da avaliação de insalubridade."),
        "II": ("Fundamentar em normas técnicas, como a NR-15.", ["A5"], "Base normativa da conclusão."),
        "III": ("Perito dispensado de vistoriar o local.", ["A5", "A4"], "Vistoria é o cerne da prova."),
        "IV": ("Contribuir na análise ergonômica e de biossegurança.", ["A5"], "Achado pertinente; o [GB] não o inclui no gabarito."),
        "V": ("Juiz pode decidir sem perícia.", ["A4"], "Falso quando a prova técnica é necessária."),
    },
    alts={
        "A": ("I, II, III, IV e V", ["A4", "A5"], "Acata III e V."),
        "B": ("I, II, III e IV, apenas", ["A5"], "Inclui III."),
        "C": ("I e II, apenas", ["A5"], "Corretos I e II. Resposta do [GB]."),
        "D": ("I, apenas", ["A5"], "Suprime a base normativa."),
        "E": ("I, II e V, apenas", ["A4", "A5"], "Inclui V."),
    },
    gb="C", status_gb="Gabarito confirmado — ver ressalva 6.1",
)

ANALISE[57] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["A2"], enun_s=["A4", "A3"],
    just_enun="Divulgação de imagens de pacientes: infração ética (A2), papel do parecer pericial (A4) e tecnicidade "
              "do documento (A3).",
    itens={
        "I": ("Avaliar violação do Código de Ética.", ["A2"], "Objeto ético do parecer."),
        "II": ("Laudo com análise técnica e fundamentação ética.", ["A2", "A3"], "Dupla fundamentação."),
        "III": ("Perícia dispensável por ser processo administrativo.", ["A4"], "Falso: a prova técnica instrui o PAD."),
        "IV": ("Perito imparcial, auxiliando o Conselho.", ["A4"], "Imparcialidade e função auxiliar."),
        "V": ("Perito pode divulgar o conteúdo do processo.", ["A2"], "Viola sigilo."),
    },
    alts={
        "A": ("I, II e V, apenas", ["A2", "A3", "A4"], "Inclui V."),
        "B": ("I, II e IV, apenas", ["A2", "A3", "A4"], "Corretos I, II e IV. Resposta do [GB]."),
        "C": ("I e II, apenas", ["A2", "A3"], "Suprime a imparcialidade do perito."),
        "D": ("I e IV, apenas", ["A2", "A4"], "Suprime a fundamentação ética do laudo."),
        "E": ("I, II e III, apenas", ["A2", "A3", "A4"], "Inclui III."),
    },
    gb="B", status_gb="Gabarito confirmado",
)

ANALISE[58] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B6"], enun_s=["B4"],
    just_enun="Natureza e alcance da reconstrução facial forense (B6) na hierarquia dos métodos de identificação (B4).",
    itens={},
    alts={
        "A": ("Reconstituição estética precisa, com identificação positiva", ["B6", "B4"], "Confunde método auxiliar com primário."),
        "B": ("Substitui a comparação odontolegal", ["B6", "B4"], "Não substitui método primário."),
        "C": ("Método indireto, auxiliar e indicativo", ["B6", "B4"], "Resposta do [GB]."),
        "D": ("Dispensa sexo, idade e ancestralidade", ["B6", "B5"], "Contraria a técnica."),
        "E": ("Software 3D dispensa anatomia", ["B6"], "Ferramenta não substitui conhecimento anatômico."),
    },
    gb="C", status_gb="Gabarito confirmado",
)

ANALISE[59] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B6"], enun_s=["B5"],
    just_enun="Fidedignidade da reconstrução facial a partir de espessura de tecidos moles (B6), dependente de "
              "variáveis antropológicas (B5).",
    itens={},
    alts={
        "A": ("Mesmas espessuras para qualquer crânio", ["B6"], "Ignora a variação individual."),
        "B": ("Observar variações por sexo, idade e grupo étnico", ["B6", "B5"], "Resposta do [GB]."),
        "C": ("Modelagem digital substitui exame antropológico", ["B6", "B5"], "Inverte a hierarquia técnica."),
        "D": ("Colar próteses sem base osteológica", ["B6"], "Sem base craniométrica não há reconstrução."),
        "E": ("Ausência de trauma ou patologia como requisito", ["B6"], "Trauma é dado a considerar, não impedimento."),
    },
    gb="B", status_gb="Gabarito confirmado",
)

ANALISE[60] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B6"], enun_s=["B4"],
    just_enun="Papel da reconstrução facial no processo de identificação: método auxiliar que conduz a "
              "identificação presuntiva (B6), posteriormente confirmada por método primário (B4).",
    itens={},
    alts={
        "A": ("Método primário que substitui o DNA", ["B4", "B6"], "Não é primário nem substitui DNA."),
        "B": ("Só pode ser feita após a identificação", ["B6", "B4"], "Inverte a finalidade."),
        "C": ("Método auxiliar para identificação presuntiva", ["B6", "B4"], "Resposta do [GB]."),
        "D": ("Sem validade científica em perícias criminais", ["B6"], "Tem validade auxiliar."),
        "E": ("Sempre por artista plástico", ["B6"], "Exige formação pericial."),
    },
    gb="C", status_gb="Gabarito confirmado",
)

ANALISE[61] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["A4"], enun_s=["B10", "A3"],
    just_enun="Perícia sobre facetas cerâmicas: padrão técnico aceitável e culpa profissional (A4), dano estético (B10), "
              "documentação (A3).",
    itens={
        "I": ("Resultado dentro do padrão técnico aceitável.", ["A4", "B10"], "Aferição de adequação técnica."),
        "II": ("Indicar negligência, imprudência ou imperícia.", ["A4"], "Culpa profissional é matéria pericial."),
        "III": ("Fotografias e prontuários são fundamentais.", ["A3"], "Base documental da análise."),
    },
    alts={
        "A": ("I, apenas", ["A4"], "Suprime a análise de culpa e a documental."),
        "B": ("II, apenas", ["A4"], "Isola a culpa."),
        "C": ("III, apenas", ["A3"], "Isola a documentação."),
        "D": ("I e III, apenas", ["A3", "A4", "B10"], "Corretos I e III. Resposta do [GB]; exclui II (ver ressalva 6.2)."),
        "E": ("I, II e III", ["A3", "A4", "B10"], "Inclui II."),
    },
    gb="D", status_gb="Gabarito confirmado — ver ressalva 6.2",
)

ANALISE[62] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["A4"], enun_s=["B10"],
    just_enun="Exame odontolegal de fratura dentária por agressão: finalidade e posição do perito (A4) e "
              "materialidade da lesão (B10).",
    itens={
        "I": ("Exame sem a presença da vítima.", ["A4", "B10"], "O exame da pessoa é o próprio objeto; a imparcialidade não se obtém por ausência."),
        "II": ("Odontolegista como assistente da acusação.", ["A4"], "Perito oficial é imparcial."),
        "III": ("Perícia contribui para classificação do delito.", ["B10", "A4"], "Materialidade e circunstâncias da lesão."),
    },
    alts={
        "A": ("I, apenas", ["A4", "B10"], "Item incorreto isolado."),
        "B": ("III, apenas", ["A4", "B10"], "Resposta do [GB]."),
        "C": ("II e III, apenas", ["A4", "B10"], "Inclui II."),
        "D": ("I e III, apenas", ["A4", "B10"], "Inclui I."),
        "E": ("I, II e III", ["A4", "B10"], "Acata I e II."),
    },
    gb="B", status_gb="Gabarito confirmado",
)

ANALISE[63] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B9"], enun_s=["B4", "B11"],
    just_enun="Identificação em acidente aéreo com corpos carbonizados (B9): escolha do método de alta confiabilidade (B4), "
              "com registro documental de apoio (B11).",
    itens={},
    alts={
        "A": ("Digitais sem cristas preservadas", ["B8", "B4"], "Sem cristas não há comparação possível."),
        "B": ("Testemunho de parentes", ["B4"], "Método secundário."),
        "C": ("Comparação odontológica AM × PM", ["B4", "B11", "B9"], "Resposta do [GB]."),
        "D": ("Comparação facial por fotos", ["B4", "B6"], "Método auxiliar."),
        "E": ("Roupas e objetos", ["B4"], "Indício, não identificação."),
    },
    gb="C", status_gb="Gabarito confirmado",
)

ANALISE[64] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["B4"], enun_s=["B11", "B12", "B5"],
    just_enun="Corpo em decomposição avançada: métodos de maior confiabilidade para identificação positiva (B4), "
              "com comparação radiográfica (B11), DNA (B12) e estimativas antropológicas (B5).",
    itens={
        "I": ("Comparação odontológica com prontuários.", ["B4", "B11"], "Método primário."),
        "II": ("DNA de tecido pulpar.", ["B4", "B12"], "Método primário."),
        "III": ("Reconhecimento facial por fotos antigas.", ["B4", "B6"], "Método secundário."),
        "IV": ("Estatura e peso estimados.", ["B5", "B4"], "Estimativa, não individualização."),
        "V": ("Declaração de vizinhos.", ["B4"], "Indício frágil."),
    },
    alts={
        "A": ("I, II, III, IV e V", ["B4", "B5", "B6", "B11", "B12"], "Mistura primários e secundários."),
        "B": ("I e V, apenas", ["B4", "B11"], "Inclui V."),
        "C": ("II, III e V, apenas", ["B4", "B6", "B12"], "Inclui III e V."),
        "D": ("I e II, apenas", ["B4", "B11", "B12"], "Corretos I e II. Resposta do [GB]."),
        "E": ("III, IV e V, apenas", ["B4", "B5", "B6"], "Só secundários."),
    },
    gb="D", status_gb="Gabarito confirmado",
)

ANALISE[65] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["B4"], enun_s=["B5", "B11"],
    just_enun="Mandíbula isolada com implantes e restaurações: características odontológicas com valor identificatório (B4), "
              "incluindo estimativa de idade dentária (B5).",
    itens={
        "I": ("Tipo, posição e número de implantes.", ["B4"], "Característica individualizadora."),
        "II": ("Padrão e material das restaurações.", ["B4"], "Característica individualizadora."),
        "III": ("Odor e coloração dos dentes.", ["B4"], "Sem valor identificatório."),
        "IV": ("Estimativa de idade pelo desgaste dentário.", ["B5", "B4"], "Estimativa antropológica."),
        "V": ("Características das gengivas e da mucosa.", ["B4"], "Tecido mole ausente no caso."),
    },
    alts={
        "A": ("I, II, III, IV e V", ["B4", "B5"], "Acata III e V."),
        "B": ("I e V, apenas", ["B4"], "Inclui V."),
        "C": ("II, III e V, apenas", ["B4"], "Só itens frágeis ou inviáveis."),
        "D": ("I e II, apenas", ["B4"], "Corretos I e II. Resposta do [GB]; exclui IV (ver ressalva 6.3)."),
        "E": ("III, IV e V, apenas", ["B4", "B5"], "Mistura itens frágeis e estimativa."),
    },
    gb="D", status_gb="Gabarito confirmado — ver ressalva 6.3",
)

ANALISE[66] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["B4"], enun_s=["B11"],
    just_enun="Princípios que sustentam o uso dos dentes na identificação: individualidade e imutabilidade relativa (B4), "
              "com apoio de registros (B11).",
    itens={
        "I": ("Individualidade.", ["B4"], "Cada arcada é única."),
        "II": ("Imutabilidade relativa.", ["B4"], "Dentes resistem, ainda que não imutavelmente, após a morte."),
        "III": ("Universalidade: todos têm a mesma disposição.", ["B4"], "Contraria a individualidade."),
        "IV": ("Mutabilidade rápida pós-morte.", ["B4"], "Contraria a resistência dos tecidos dentários."),
        "V": ("Hereditariedade direta das arcadas.", ["B4"], "Princípio inexistente na doutrina."),
    },
    alts={
        "A": ("I, II, III, IV e V", ["B4"], "Acata princípios inexistentes ou contrários."),
        "B": ("I, II e V", ["B4"], "Inclui V."),
        "C": ("I e II, apenas", ["B4"], "Corretos I e II. Resposta do [GB]."),
        "D": ("II e III, apenas", ["B4"], "Inclui III."),
        "E": ("I e III, apenas", ["B4"], "Inclui III."),
    },
    gb="C", status_gb="Gabarito confirmado",
)

ANALISE[67] = dict(
    tipo="Objetiva — assertivas combinatórias", status="Integral",
    enun_p=["B4"], enun_s=["B11", "B7"],
    just_enun="Corpo submerso por 12 dias: procedimentos científicos para identificação positiva (B4), com imagem (B11); "
              "métodos secundários não alcançam esse fim (B7).",
    itens={
        "I": ("Comparação de radiografias AM e PM.", ["B4", "B11"], "Método primário."),
        "II": ("Análise de restaurações e próteses.", ["B4"], "Característica individualizadora."),
        "III": ("Reconhecimento visual por familiares.", ["B4"], "Método secundário."),
        "IV": ("Padrão de mordida em alimentos.", ["B7"], "Vestígio; não identifica o corpo."),
        "V": ("Tomografia e comparação digital da arcada.", ["B4", "B11"], "Comparação por imagem."),
    },
    alts={
        "A": ("I, II, III, IV e V", ["B4", "B7", "B11"], "Acata III e IV."),
        "B": ("I e II, apenas", ["B4", "B11"], "Corretos I e II. Resposta do [GB]; exclui V (ver ressalva 6.4)."),
        "C": ("I, II e III, apenas", ["B4", "B11"], "Inclui III."),
        "D": ("II e IV, apenas", ["B4", "B7"], "Inclui IV."),
        "E": ("III, IV e V, apenas", ["B4", "B7", "B11"], "Mistura secundário, vestígio e imagem."),
    },
    gb="B", status_gb="Gabarito confirmado — ver ressalva 6.4",
)

ANALISE[68] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B7"], enun_s=[],
    just_enun="Primeiro passo técnico diante de marca de mordida: documentação fotográfica antes de qualquer intervenção (B7).",
    itens={},
    alts={
        "A": ("Gesso diretamente sobre a marca", ["B7"], "Intervenção antes do registro."),
        "B": ("Fotografar com escala e iluminação ortogonal a 90°", ["B7"], "Resposta do [GB]."),
        "C": ("Swab seco imediato", ["B7", "B12"], "Coleta antes do registro compromete a morfologia."),
        "D": ("Moldagem sem registro prévio", ["B7"], "Suprime a etapa documental."),
        "E": ("Marcar a pele com caneta", ["B7"], "Altera a evidência."),
    },
    gb="B", status_gb="Gabarito confirmado",
)

ANALISE[69] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B7"], enun_s=["B12", "A3"],
    just_enun="Coleta e conservação de alimento mordido: documentação e moldagem (B7), preservação de material biológico (B12) "
              "e cadeia de custódia (A3).",
    itens={},
    alts={
        "A": ("Fotografar com escala e moldar com silicone de adição antes do congelamento", ["B7", "B12", "A3"], "Resposta do [GB]."),
        "B": ("Lavar em água corrente", ["B7", "B12"], "Destrói vestígio biológico."),
        "C": ("Congelar sem documentação", ["B7", "A3"], "Perde a morfologia e a rastreabilidade."),
        "D": ("Moldar com gesso e guardar em temperatura ambiente", ["B7"], "Gesso não é indicado para molde de mordida."),
        "E": ("Cortar a região e guardar em álcool 70%", ["B7", "B12"], "Altera a peça e o material biológico."),
    },
    gb="A", status_gb="Gabarito confirmado",
)

ANALISE[70] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B7"], enun_s=["B12"],
    just_enun="Mordida em mama com possível saliva: compatibilizar coleta de DNA (B12) e preservação morfológica (B7).",
    itens={},
    alts={
        "A": ("Gaze com álcool para limpar a área", ["B7", "B12"], "Destrói o material genético."),
        "B": ("Swab estéril umedecido em água destilada, antes de aplicação tópica", ["B7", "B12"], "Resposta do [GB]."),
        "C": ("Moldagem imediata sem coleta de DNA", ["B7", "B12"], "Perde a chance de material genético."),
        "D": ("Fotografar e aplicar talco forense", ["B7"], "Talco contamina a área."),
        "E": ("Raspar a pele com bisturi", ["B7"], "Procedimento invasivo e lesivo à evidência."),
    },
    gb="B", status_gb="Gabarito confirmado",
)

ANALISE[71] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B7"], enun_s=["B4"],
    just_enun="Comparação de três marcas de mordida: método comparativo com modelo dentário e sobreposição proporcional (B7), "
              "na lógica de individualização (B4).",
    itens={},
    alts={
        "A": ("Escolher só a marca mais nítida", ["B7"], "Descarta evidência comparável."),
        "B": ("Sobreposição digital de cada marca com o mesmo modelo", ["B7", "B4"], "Resposta do [GB]."),
        "C": ("Comparar apenas fotografias entre si", ["B7"], "Sem modelo não há individualização."),
        "D": ("Analisar só a profundidade", ["B7"], "Parâmetro insuficiente."),
        "E": ("Radiografar a área mordida", ["B11", "B7"], "Não avalia a arcada do suspeito."),
    },
    gb="B", status_gb="Gabarito confirmado",
)

ANALISE[72] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B7"], enun_s=["A3", "A2"],
    just_enun="Falha de documentação e acondicionamento em caso de maus-tratos: cadeia de custódia do vestígio (B7) "
              "e valor probatório do documento (A3).",
    itens={},
    alts={
        "A": ("Desconsideração só se o agressor for menor", ["B7", "A3"], "Critério inexistente."),
        "B": ("Laudo aceito se o perito comprovar autoria das fotos", ["A3", "B7"], "Não sana a quebra da cadeia."),
        "C": ("Perda de valor probatório por quebra da cadeia de custódia", ["B7", "A3"], "Resposta do [GB]."),
        "D": ("Erro irrelevante por autenticação por software", ["A3"], "Software não supre o registro formal."),
        "E": ("Fotos servem se tiverem boa resolução", ["B7", "A3"], "Qualidade de imagem não substitui custódia."),
    },
    gb="C", status_gb="Gabarito confirmado",
)

ANALISE[73] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B8"], enun_s=[],
    just_enun="Princípio da dactiloscopia que sustenta a permanência das cristas do nascimento à morte (B8).",
    itens={},
    alts={
        "A": ("Mutabilidade", ["B8"], "Contrário ao enunciado."),
        "B": ("Perenidade", ["B8"], "Resposta do [GB]."),
        "C": ("Analogia", ["B8"], "Não é princípio datiloscópico."),
        "D": ("Reversibilidade", ["B8"], "Não existe."),
        "E": ("Generalidade", ["B8"], "Não é o princípio em causa."),
    },
    gb="B", status_gb="Gabarito confirmado",
)

ANALISE[74] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B8"], enun_s=[],
    just_enun="Classificação de impressão digital invisível a olho nu, revelada por pó (B8).",
    itens={},
    alts={
        "A": ("Visíveis", ["B8"], "São as perceptíveis sem tratamento."),
        "B": ("Moldadas", ["B8"], "Impressas em material plástico."),
        "C": ("Plásticas", ["B8"], "Deformam o suporte."),
        "D": ("Latentes", ["B8"], "Resposta do [GB]."),
        "E": ("Pigmentadas", ["B8"], "Resultam de substância corante."),
    },
    gb="D", status_gb="Gabarito confirmado",
)

ANALISE[75] = dict(
    tipo="Objetiva — alternativa única", status="ANULADA",
    enun_p=["B8"], enun_s=[],
    just_enun="Classificação de padrão papilar descrito como linhas que partem de um lado e retornam ao mesmo lado (B8).",
    itens={},
    alts={
        "A": ("Arco simples", ["B8"], "Sem recurvatura."),
        "B": ("Presilha interna", ["B8"], "Uma única inflexão, com delta à esquerda."),
        "C": ("Presilha externa", ["B8"], "Uma única inflexão, com delta à direita."),
        "D": ("Verticilo", ["B8"], "Duas inflexões e dois deltas."),
        "E": ("Arco em tenda", ["B8"], "Elevação central, sem delta."),
    },
    gb="*", status_gb="ANULADA — sem alternativa correta oficial",
)

ANALISE[76] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B8"], enun_s=["B4"],
    just_enun="Uso de banco nacional de impressões digitais para correspondência de cadáver sem documentação (B8), "
              "com finalidade identificatória (B4).",
    itens={},
    alts={
        "A": ("Antropometria forense", ["B5"], "Medidas corporais, não cristas."),
        "B": ("Grafotecnia", ["A3"], "Exame de escritas."),
        "C": ("Identificação civil e criminal", ["B8", "B4"], "Resposta do [GB]."),
        "D": ("Datiloscopia genética", ["B8", "B12"], "Expressão inexistente."),
        "E": ("Hemotipagem forense", ["B12"], "Sangue, não digitais."),
    },
    gb="C", status_gb="Gabarito confirmado",
)

ANALISE[77] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["B8"], enun_s=[],
    just_enun="Elementos de comparação papilar — bifurcações e terminações — usados na confirmação de autoria (B8).",
    itens={},
    alts={
        "A": ("Pontos de coincidência linear", ["B8"], "Terminologia inexistente."),
        "B": ("Padrões de rugosidade dérmica", ["B8"], "Não é o conceito."),
        "C": ("Elementos dérmicos secundários", ["B8"], "Terminologia inexistente."),
        "D": ("Pontos de convergência epitelial", ["B8"], "Terminologia inexistente."),
        "E": ("Minúcias", ["B8"], "Resposta do [GB]."),
    },
    gb="E", status_gb="Gabarito confirmado",
)

ANALISE[78] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["A2"], enun_s=[],
    just_enun="Publicidade com “antes e depois” e autodenominação de “melhor especialista”: infração ao Código de Ética (A2).",
    itens={},
    alts={
        "A": ("Publicação científica sem autorização", ["A2"], "Não há conteúdo científico."),
        "B": ("Publicidade sensacionalista e autopromocional", ["A2"], "Resposta do [GB]."),
        "C": ("Concorrência desleal por exercício ilegal", ["A2", "A1"], "Não há exercício ilegal."),
        "D": ("Propaganda de serviços gratuitos", ["A2"], "Não é o caso."),
        "E": ("Divulgação de técnicas sigilosas", ["A2"], "Não é o caso."),
    },
    gb="B", status_gb="Gabarito confirmado",
)

ANALISE[79] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["A2"], enun_s=["A4"],
    just_enun="Entrevista à imprensa com dados clínicos e odontológicos de paciente: violação de sigilo (A2) no exercício "
              "de função pericial (A4).",
    itens={},
    alts={
        "A": ("Falta ética grave por violação de sigilo", ["A2"], "Resposta do [GB]."),
        "B": ("Exercício ilegal da perícia forense", ["A4"], "Não é o vício do caso."),
        "C": ("Comunicação social de interesse público", ["A2"], "Interesse público não afasta o sigilo."),
        "D": ("Dever de colaboração com a imprensa", ["A2"], "Dever inexistente nesses termos."),
        "E": ("Conduta aceitável por relevância jornalística", ["A2"], "Relevância não autoriza."),
    },
    gb="A", status_gb="Gabarito confirmado",
)

ANALISE[80] = dict(
    tipo="Objetiva — alternativa única", status="Integral",
    enun_p=["A2"], enun_s=[],
    just_enun="Crítica pública ao tratamento de outro profissional em rede social: desrespeito entre colegas (A2).",
    itens={},
    alts={
        "A": ("Liberdade de expressão profissional", ["A2"], "Não ampara a crítica pública a colega."),
        "B": ("Falta ética por desrespeito e concorrência desleal", ["A2"], "Resposta do [GB]."),
        "C": ("Crítica científica permitida pelo CFO", ["A2"], "Não há previsão nesses termos."),
        "D": ("Comunicação obrigatória de erro ao paciente", ["A2"], "Dever é com o paciente, não com a rede."),
        "E": ("Dever de corrigir publicamente outro profissional", ["A2"], "Dever inexistente."),
    },
    gb="B", status_gb="Gabarito confirmado",
)
