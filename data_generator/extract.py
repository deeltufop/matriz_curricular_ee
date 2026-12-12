"""Extrai as disciplinas da planilha da matriz curricular para JSON.

Lê a aba `matriz_ufop` e gera:
  - data/curriculo.json  (dados completos, formato canônico)
  - data/curriculo.js    (mesmo conteúdo em um <script>, que funciona abrindo o
                          index.html direto do disco e no GitHub Pages)

Uso: python data_generator/extract.py [planilha.xlsx]
"""

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_XLSX = Path(__file__).resolve().parent / "matrix.xlsx"
SHEET_NAME = "matriz_ufop"
OUT_DIR = ROOT / "data"

CODE_RE = re.compile(r"^[A-Z]{3}\d{3}$")
HOURS_RE = re.compile(r"^(\d+)h$", re.IGNORECASE)
PLACEHOLDER_SUMMARY = {"", "frase"}

# Colunas obrigatórias do cabeçalho (a posição de cada uma não importa).
REQUIRED_COLUMNS = ("TIPO", "CÓDIGO", "LEGENDA", "PRÉ-REQUISITO", "CHS", "AULAS", "NOME CURTO")

# TEMA usado em atividades (que na planilha têm TIPO = OBRIGATORIA).
ACTIVITY_THEME = "ATIVIDADE"

# Nas obrigatórias, a coluna LEGENDA define o grupo (e a cor).
LEGEND_TO_GROUP = {
    "BASICO": "basico",
    "PROFISSIONALIZANTE": "prof",
}

GROUPS = {
    "basico": {"label": "Núcleo Básico", "color": "#ffff00"},
    "prof": {"label": "Profissionalizante", "color": "#00b050"},
    "eletiva": {"label": "Eletivas", "color": "#f8cbad"},
    "atividade": {"label": "Atividades", "color": "#9dc3e6"},
}

# Nomes de exibição dos temas de eletivas. Um tema novo na planilha usa o próprio texto.
THEME_LABELS = {
    "CONTROLE": "Controle",
    "SEP": "Sistemas Elétricos de Potência",
    "TELECOM": "Telecomunicações",
}


def text(value):
    return "" if value is None else str(value).strip()


def to_int(value):
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return None


def read_header(ws):
    """Acha a linha de cabeçalho (a que tem "CÓDIGO") e mapeia nome -> coluna (1-based)."""
    for row in range(1, ws.max_row + 1):
        if "CÓDIGO" not in {text(c.value).upper() for c in ws[row]}:
            continue

        columns = {}
        for cell in ws[row]:
            name = text(cell.value).upper()
            if name and name not in columns:
                columns[name] = cell.column
        columns["NOME"] = next(
            (col for name, col in columns.items() if name.startswith("DISCIPLINAS")), None
        )

        missing = [n for n in (*REQUIRED_COLUMNS, "NOME") if not columns.get(n)]
        if missing:
            sys.exit(f"Cabeçalho (linha {row}) sem as colunas: {', '.join(missing)}")

        # Os pré-requisitos ocupam as colunas entre PRÉ-REQUISITO e CHS.
        prereq_cols = range(columns["PRÉ-REQUISITO"], columns["CHS"])
        # AULAS ocupa duas colunas: T (teóricas) e P (práticas).
        columns["T"], columns["P"] = columns["AULAS"], columns["AULAS"] + 1
        return row, columns, prereq_cols

    sys.exit("Cabeçalho não encontrado: nenhuma linha tem a coluna CÓDIGO.")


def parse_prereqs(ws, row, prereq_cols):
    """Retorna (códigos, horas mínimas, horas mínimas de extensão, texto)."""
    codes, parts = [], []
    min_hours = min_extension_hours = None
    for col in prereq_cols:
        cell = text(ws.cell(row, col).value)
        if not cell:
            continue
        parts.append(cell)
        tokens = cell.split()
        hours = HOURS_RE.match(tokens[0])
        if hours:
            value = int(hours.group(1))
            if len(tokens) > 1 and tokens[1].upper() == "EX":
                min_extension_hours = value
            else:
                min_hours = value
            continue
        for token in tokens:
            if CODE_RE.match(token) and token not in codes:
                codes.append(token)
    return codes, min_hours, min_extension_hours, " ".join(parts)


def build_course(ws, row, columns, prereq_cols, order, problems):
    def cell(name):
        col = columns.get(name)
        return text(ws.cell(row, col).value) if col else ""

    code = cell("CÓDIGO")
    kind = cell("TIPO").upper()
    theme = cell("TEMA").upper()
    legend = cell("LEGENDA").upper()

    if theme == ACTIVITY_THEME or kind == "ATIVIDADE":
        group, theme = "atividade", ""
    elif kind == "ELETIVA":
        group = "eletiva"
        if not theme:
            problems.append(f"{code} (linha {row}): eletiva sem TEMA.")
    elif kind == "OBRIGATORIA":
        group = LEGEND_TO_GROUP.get(legend)
        theme = ""
        if group is None:
            problems.append(f"{code} (linha {row}): LEGENDA desconhecida '{legend}'.")
            group = "prof"
    else:
        problems.append(f"{code} (linha {row}): TIPO inválido ou vazio '{kind}'.")
        group = "prof"

    prereqs, min_hours, min_extension_hours, prereq_text = parse_prereqs(ws, row, prereq_cols)

    syllabus = cell("EMENTA")
    if syllabus.endswith("/"):
        syllabus += code
    summary = cell("FRASE")
    if summary.lower() in PLACEHOLDER_SUMMARY:
        summary = ""

    return {
        "code": code,
        "name": cell("NOME"),
        "shortName": cell("NOME CURTO"),
        "group": group,
        "legend": legend,
        "theme": theme,
        "period": to_int(cell("PER")),
        "theoryClasses": to_int(cell("T")),
        "practiceClasses": to_int(cell("P")),
        "hours": to_int(cell("CHS")),
        "prereqs": prereqs,
        "prereqText": prereq_text,
        "minHours": min_hours,
        "minExtensionHours": min_extension_hours,
        "summary": summary,
        "syllabusUrl": syllabus,
        "required": kind == "OBRIGATORIA",
        "order": order,
    }


def extract(xlsx_path):
    ws = load_workbook(xlsx_path, data_only=True)[SHEET_NAME]
    header_row, columns, prereq_cols = read_header(ws)

    courses, seen, warnings, problems = [], {}, [], []

    for row in range(header_row + 1, ws.max_row + 1):
        code = text(ws.cell(row, columns["CÓDIGO"]).value)

        if not CODE_RE.match(code):
            # Linha com TIPO mas sem código válido é provável erro de digitação.
            if text(ws.cell(row, columns["TIPO"]).value):
                problems.append(f"Linha {row}: código inválido ou vazio '{code}'.")
            continue

        if code in seen:
            warnings.append(f"Linha {row}: {code} repetida (já lida na linha {seen[code]}).")
            continue
        seen[code] = row
        courses.append(build_course(ws, row, columns, prereq_cols, len(courses) + 1, problems))

    return courses, warnings, problems


def validate(courses):
    problems = []
    codes = {c["code"] for c in courses}
    for c in courses:
        for p in c["prereqs"]:
            if p not in codes:
                problems.append(f"{c['code']}: pré-requisito {p} não existe na planilha.")
        if c["group"] in ("basico", "prof") and c["required"] and not c["period"]:
            problems.append(f"{c['code']}: sem período.")
        if not c["hours"]:
            problems.append(f"{c['code']}: sem carga horária (CHS).")
        if not c["shortName"]:
            problems.append(f"{c['code']}: sem nome curto.")
    return problems


def build_themes(courses):
    themes = []
    for c in courses:
        if c["theme"] and c["theme"] not in {t["id"] for t in themes}:
            themes.append({"id": c["theme"], "label": THEME_LABELS.get(c["theme"], c["theme"].title())})
    return themes


def main():
    xlsx_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_XLSX
    if not xlsx_path.exists():
        sys.exit(f"Planilha não encontrada: {xlsx_path}")

    courses, warnings, problems = extract(xlsx_path)
    problems += validate(courses)

    payload = {
        "meta": {
            "source": xlsx_path.name,
            "generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "total": len(courses),
        },
        "groups": GROUPS,
        "themes": build_themes(courses),
        "courses": courses,
    }

    OUT_DIR.mkdir(exist_ok=True)
    body = json.dumps(payload, ensure_ascii=False, indent=2)
    (OUT_DIR / "curriculo.json").write_text(body + "\n", encoding="utf-8")
    (OUT_DIR / "curriculo.js").write_text(
        "// Gerado por tools/extract_curriculum.py. Não edite à mão.\n"
        f"window.CURRICULUM_DATA = {body};\n",
        encoding="utf-8",
    )

    counts = {}
    for c in courses:
        counts[c["group"]] = counts.get(c["group"], 0) + 1
    print(f"{len(courses)} disciplinas extraídas de '{xlsx_path.name}':")
    for group, count in counts.items():
        print(f"  {GROUPS[group]['label']}: {count}")
    if warnings:
        print(f"AVISO: {len(warnings)} linhas repetidas ignoradas (vale a primeira ocorrência).")
    for message in problems:
        print(f"PROBLEMA: {message}")
    print(f"Arquivos gerados em {OUT_DIR}")
    if problems:
        sys.exit(1)


if __name__ == "__main__":
    main()
