# -*- coding: utf-8 -*-
"""Extrai as 80 questoes da prova FGV PCPI 2026 (Odontolegista) e gera dados_pcpi.py."""
import re, os, json

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(ROOT, "google_drive", "prova_pcpi.txt")

t = open(SRC).read()
t = re.sub(r"\n===== PAGE \d+ =====\n", "\n", t)
t = re.sub(r"POLÍCIA CIVIL DO ESTADO DO PIAUÍ – PCPI FGV CONHECIMENTO\s*\n", "", t)
t = re.sub(r"PERITO OFICIAL CRIMINAL ODONTOLEGISTA\s+PÁGINA \d+\s*\n", "", t)
t = re.sub(r"-{20,}[ ]*\n?", "\n", t)

GAB = """1D 2C 3B 4E 5B 6C 7B 8E 9A 10B 11E 12C 13A 14B 15B 16C 17C 18D 19E 20D
21A 22A 23A 24A 25D 26* 27* 28A 29E 30D 31A 32* 33B 34B 35A 36D 37A 38E 39E 40D
41B 42A 43A 44A 45B 46B 47C 48C 49A 50B 51E 52* 53* 54E 55D 56C 57B 58C 59B 60C
61D 62B 63C 64D 65D 66C 67B 68B 69A 70B 71B 72C 73B 74D 75* 76C 77E 78B 79A 80B"""
gab = {}
for tok in GAB.split():
    k, v = tok[:-1], tok[-1]
    gab[int(k)] = v

lines = [l.rstrip() for l in t.split("\n")]
starts = {}
for i, l in enumerate(lines):
    s = l.strip()
    if re.fullmatch(r"\d{1,2}", s):
        k = int(s)
        nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
        if 1 <= k <= 80 and nxt and not re.fullmatch(r"\d{1,2}", nxt) \
           and not nxt.startswith("(A)") and len(nxt) > 15:
            starts[k] = i

order = sorted(starts)
bodies = {}
for idx, k in enumerate(order):
    end = starts[order[idx + 1]] if idx + 1 < len(order) else len(lines)
    blk = [l.strip() for l in lines[starts[k]:end] if l.strip()]
    bodies[k] = blk

# separa enunciado de alternativas
import unicodedata
def split_alts(blk):
    enun, alts, cur = [], {}, None
    for l in blk[1:]:
        m = re.match(r"^\(([A-E])\)\s*(.*)$", l)
        if m:
            cur = m.group(1)
            alts[cur] = m.group(2)
        elif cur:
            alts[cur] += " " + l
        else:
            enun.append(l)
    return " ".join(enun), alts

DADOS = {}
for k in sorted(bodies):
    e, a = split_alts(bodies[k])
    e = re.sub(r"^(Raciocínio|Noções de|Conhecimentos|Língua|Perito|Redação).*$", "", e).strip()
    e = re.sub(r"\s+", " ", e)
    a = {kk: re.sub(r"\s+", " ", vv).strip() for kk, vv in a.items()}
    DADOS[k] = {"enunciado": e, "alternativas": a, "gabarito": gab[k]}

# Q80: corta o cabecalho de Redacao que entrou no enunciado
if 80 in DADOS:
    DADOS[80]["enunciado"] = DADOS[80]["enunciado"].split("Redação Perito Oficial Criminal")[0].strip()
if 80 in DADOS:
    DADOS[80]["alternativas"]["E"] = DADOS[80]["alternativas"]["E"].split("Redação Perito Oficial Criminal")[0].strip()

out = ["# -*- coding: utf-8 -*-",
       '"""Fonte unica: questoes, alternativas e gabarito (FGV/PCPI 2026, Odontolegista).',
       "Gerado por parse_pcpi.py a partir do PDF da prova. Nao editar a mao.",
       '"""', "", "GABARITO = {"]
for k in sorted(DADOS):
    out.append(f"    {k}: {DADOS[k]['gabarito']!r},")
out += ["}", "", "QUESTIONS = {"]
for k in sorted(DADOS):
    out.append(f"    {k}: {{")
    out.append(f"        'enunciado': {DADOS[k]['enunciado']!r},")
    out.append("        'alternativas': {")
    for l in "ABCDE":
        if l in DADOS[k]["alternativas"]:
            out.append(f"            {l!r}: {DADOS[k]['alternativas'][l]!r},")
    out.append("        },")
    out.append("    },")
out.append("}")
open(os.path.join(HERE, "dados_pcpi.py"), "w").write("\n".join(out) + "\n")
json.dump(DADOS, open(os.path.join(HERE, "questoes.json"), "w"), ensure_ascii=False, indent=1)

print("questoes:", len(DADOS), "sem 5 alts:", [k for k in DADOS if len(DADOS[k]["alternativas"]) != 5])
print("anuladas:", [k for k in DADOS if DADOS[k]["gabarito"] == "*"])
