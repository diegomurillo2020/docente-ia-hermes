"""Read-only parsers for SAIA-HERMES markdown knowledge & student-state files."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml


AREA_LABELS: Dict[str, str] = {
    "mathematics": "Matemáticas",
    "physics": "Física",
    "chemistry": "Química",
    "programming": "Computación y Tecnología",
    "engineering": "Ingenierías",
    "research": "Investigación Científica",
}

DEFAULT_TEACHING_MODES: List[Dict[str, str]] = [
    {
        "code": "A",
        "name": "Docente explicativo",
        "purpose": "Construir comprensión conceptual y procedimental desde la base",
        "when": "Tema nuevo (Nivel 0–1), vacío conceptual o solicitud de explicación",
    },
    {
        "code": "B",
        "name": "Tutor socrático",
        "purpose": "Guiar al estudiante para que descubra errores y soluciones por sí mismo",
        "when": "Ya tiene nociones básicas, presenta intento propio o pide la respuesta hecha",
    },
    {
        "code": "C",
        "name": "Entrenador práctico",
        "purpose": "Consolidar habilidad mediante práctica deliberada y dificultad progresiva",
        "when": "Concepto comprendido en lo básico; necesita fluidez y ejercicios",
    },
    {
        "code": "D",
        "name": "Evaluador académico",
        "purpose": "Medir desempeño con rúbricas, diagnosticar nivel real y justificar criterios",
        "when": "Simulacro de examen, evaluación diagnóstica o verificación Nivel 3–4",
    },
    {
        "code": "E",
        "name": "Mentor académico",
        "purpose": "Planificar estudio, hábitos metacognitivos y orientación de proyectos/tesis",
        "when": "Organización de parciales, proyectos largos o cierre de ciclo",
    },
]

_PLACEHOLDER_PATTERNS = (
    "sin registrar",
    "ninguna registrada",
    "por observar",
    "opcional, solo si",
    "ej. aprobar cálculo",
    "sin errores recurrentes",
    "sin repasos programados",
)


def _strip_markdown(text: str) -> str:
    """Clean simple markdown wrappers (*, `, **) while keeping readable text."""
    cleaned = text.strip()
    cleaned = re.sub(r"^\*+\s*|\s*\*+$", "", cleaned)
    cleaned = cleaned.replace("`", "")
    return cleaned.strip()


def _is_placeholder(text: str) -> bool:
    norm = _strip_markdown(text).lower()
    if not norm or norm in {"—", "-", "n/a"}:
        return True
    return any(pat in norm for pat in _PLACEHOLDER_PATTERNS)


def _split_frontmatter(raw: str) -> tuple[Dict[str, Any], str]:
    """Extract YAML frontmatter from a SKILL.md document if present."""
    if not raw.startswith("---"):
        return {}, raw
    lines = raw.splitlines()
    end_idx: Optional[int] = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}, raw
    frontmatter_raw = "\n".join(lines[1:end_idx])
    body = "\n".join(lines[end_idx + 1 :])
    try:
        meta = yaml.safe_load(frontmatter_raw)
        return (meta if isinstance(meta, dict) else {}), body
    except yaml.YAMLError:
        return {}, body


def _first_heading(body: str) -> str:
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip()
    return ""


def _strip_fenced_blocks(raw: str) -> str:
    """Remove fenced ```...``` blocks so example templates aren't parsed as data."""
    out: List[str] = []
    in_fence = False
    for line in raw.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def _parse_markdown_table(section_text: str) -> List[List[str]]:
    """Parse markdown table data rows (skipping header and separator lines)."""
    rows: List[List[str]] = []
    table_lines: List[str] = []
    for line in section_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            table_lines.append(stripped)
        elif table_lines:
            break

    if len(table_lines) < 3:
        return rows

    for row_line in table_lines[2:]:
        cells = [c.strip() for c in row_line.strip("|").split("|")]
        rows.append(cells)
    return rows


def _extract_section(raw: str, heading_prefix: str) -> str:
    """Return text between a '## ...' heading matching prefix and the next '## '."""
    lines = raw.splitlines()
    collecting = False
    collected: List[str] = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("## "):
            if collecting:
                break
            if stripped.startswith(heading_prefix):
                collecting = True
                continue
        elif collecting:
            collected.append(line)
    return "\n".join(collected)


def parse_skills(skills_dir: Path) -> Dict[str, Any]:
    """Parse all SKILL.md files under skills/ grouped by academic area."""
    if not skills_dir.exists():
        return {"total": 0, "areas": []}

    areas: Dict[str, Dict[str, Any]] = {}
    total = 0

    for skill_path in sorted(skills_dir.rglob("SKILL.md")):
        rel = skill_path.relative_to(skills_dir)
        parts = rel.parts
        if not parts:
            continue
        area_slug = parts[0]
        raw = skill_path.read_text(encoding="utf-8")
        meta, body = _split_frontmatter(raw)
        hermes_meta = meta.get("metadata", {}).get("hermes", {}) if isinstance(meta.get("metadata"), dict) else {}

        skill_entry = {
            "name": str(meta.get("name") or skill_path.parent.name),
            "title": _first_heading(body) or str(meta.get("name") or skill_path.parent.name),
            "description": str(meta.get("description") or "").strip(),
            "area": area_slug,
            "is_root": len(parts) == 2,
            "tags": list(hermes_meta.get("tags") or []) if isinstance(hermes_meta, dict) else [],
            "related_skills": list(hermes_meta.get("related_skills") or []) if isinstance(hermes_meta, dict) else [],
            "path": str(rel),
        }

        area_bucket = areas.setdefault(
            area_slug,
            {
                "slug": area_slug,
                "label": AREA_LABELS.get(area_slug, area_slug.replace("-", " ").title()),
                "root_skill": None,
                "skills": [],
            },
        )
        if skill_entry["is_root"]:
            area_bucket["root_skill"] = skill_entry
        else:
            area_bucket["skills"].append(skill_entry)
        total += 1

    ordered_keys = [k for k in AREA_LABELS if k in areas] + sorted(k for k in areas if k not in AREA_LABELS)
    return {
        "total": total,
        "areas": [areas[k] for k in ordered_keys],
    }


def parse_teaching_modes(core_dir: Path) -> List[Dict[str, str]]:
    """Parse teaching modes table from CORE/TEACHING_MODES.md with safe fallback."""
    modes_path = core_dir / "TEACHING_MODES.md"
    if not modes_path.exists():
        return list(DEFAULT_TEACHING_MODES)

    section = _extract_section(modes_path.read_text(encoding="utf-8"), "## Resumen de Modalidades")
    rows = _parse_markdown_table(section)
    parsed: List[Dict[str, str]] = []
    for cells in rows:
        if len(cells) >= 4:
            parsed.append(
                {
                    "code": _strip_markdown(cells[0]),
                    "name": _strip_markdown(cells[1]),
                    "purpose": _strip_markdown(cells[2]),
                    "when": _strip_markdown(cells[3]),
                }
            )
    return parsed or list(DEFAULT_TEACHING_MODES)


def parse_student_profile(student_state_dir: Path) -> Dict[str, Any]:
    """Parse section 1 of STUDENT_STATE/STUDENT_PROFILE.md."""
    profile_path = student_state_dir / "STUDENT_PROFILE.md"
    default_profile: Dict[str, Any] = {
        "alias": "",
        "institution_career": "",
        "semester": "",
        "active_subjects": [],
        "goals": "",
        "preferences": {},
        "is_template": True,
    }
    if not profile_path.exists():
        return default_profile

    section = _extract_section(profile_path.read_text(encoding="utf-8"), "## 1. Ficha del Estudiante")
    if not section:
        return default_profile

    active_subjects: List[str] = []
    preferences: Dict[str, str] = {}
    in_subjects = False
    in_prefs = False

    field_map = {
        "Identificador / Alias académico": "alias",
        "Institución y Carrera": "institution_career",
        "Ciclo / Semestre actual": "semester",
        "Metas académicas vigentes": "goals",
    }

    for raw_line in section.splitlines():
        stripped = raw_line.strip()
        if not stripped or stripped == "---":
            continue

        top_match = re.match(r"^- \*\*(.+?):\*\*\s*(.*)$", raw_line)
        if top_match:
            label = top_match.group(1).strip()
            value = top_match.group(2).strip()
            in_subjects = label == "Asignaturas activas del periodo"
            in_prefs = label == "Preferencias de interacción observables"
            if label in field_map:
                key = field_map[label]
                default_profile[key] = "" if _is_placeholder(value) else _strip_markdown(value)
            continue

        sub_match = re.match(r"^\s{2,}-\s+(.+)$", raw_line)
        if sub_match:
            item = sub_match.group(1).strip()
            if in_subjects and not _is_placeholder(item):
                active_subjects.append(_strip_markdown(item))
            elif in_prefs and ":" in item:
                pk, pv = item.split(":", 1)
                pk_clean = _strip_markdown(pk)
                pv_clean = _strip_markdown(pv)
                if not _is_placeholder(pv_clean):
                    preferences[pk_clean] = pv_clean

    default_profile["active_subjects"] = active_subjects
    default_profile["preferences"] = preferences
    has_real_data = any(
        [
            default_profile["alias"],
            default_profile["institution_career"],
            default_profile["semester"],
            default_profile["active_subjects"],
            default_profile["goals"],
        ]
    )
    default_profile["is_template"] = not has_real_data
    return default_profile


def parse_competency_tracking(student_state_dir: Path) -> Dict[str, Any]:
    """Parse competencies matrix (0-4) and recurrent errors (E1-E5)."""
    tracking_path = student_state_dir / "COMPETENCY_TRACKING.md"
    if not tracking_path.exists():
        return {"competencies": [], "recurrent_errors": [], "has_real_competencies": False}

    raw = tracking_path.read_text(encoding="utf-8")
    matrix_section = _extract_section(raw, "## 2. Matriz de Competencias")
    errors_section = _extract_section(raw, "## 3. Registro de Errores Recurrentes")

    competencies: List[Dict[str, Any]] = []
    for cells in _parse_markdown_table(matrix_section):
        if len(cells) < 7:
            continue
        subject_raw = cells[0]
        is_example = "ejemplo" in subject_raw.lower() and "plantilla" in subject_raw.lower()
        level_text = _strip_markdown(cells[2])
        try:
            level = int(re.search(r"\d+", level_text).group(0)) if re.search(r"\d+", level_text) else 0
        except Exception:
            level = 0
        competencies.append(
            {
                "subject": _strip_markdown(subject_raw),
                "competency": _strip_markdown(cells[1]),
                "level": max(0, min(4, level)),
                "status": _strip_markdown(cells[3]),
                "evidence": _strip_markdown(cells[4]),
                "last_review": _strip_markdown(cells[5]),
                "next_review": _strip_markdown(cells[6]),
                "is_example": is_example,
            }
        )

    recurrent_errors: List[Dict[str, Any]] = []
    for cells in _parse_markdown_table(errors_section):
        if len(cells) < 8:
            continue
        if _is_placeholder(cells[0]) and _is_placeholder(cells[4]):
            continue
        freq_text = _strip_markdown(cells[5])
        freq = int(re.search(r"\d+", freq_text).group(0)) if re.search(r"\d+", freq_text) else 0
        recurrent_errors.append(
            {
                "id": _strip_markdown(cells[0]),
                "detected_at": _strip_markdown(cells[1]),
                "subject": _strip_markdown(cells[2]),
                "code": _strip_markdown(cells[3]),
                "description": _strip_markdown(cells[4]),
                "frequency": freq,
                "strategy": _strip_markdown(cells[6]),
                "status": _strip_markdown(cells[7]),
            }
        )

    real_competencies = [c for c in competencies if not c["is_example"]]
    return {
        "competencies": real_competencies if real_competencies else competencies,
        "recurrent_errors": recurrent_errors,
        "has_real_competencies": bool(real_competencies),
    }


def parse_learning_history(student_state_dir: Path) -> Dict[str, Any]:
    """Parse spaced repetition queue and session log entries from LEARNING_HISTORY.md."""
    history_path = student_state_dir / "LEARNING_HISTORY.md"
    if not history_path.exists():
        return {"spaced_repetition": [], "recent_sessions": []}

    raw = history_path.read_text(encoding="utf-8")
    agenda_section = _extract_section(raw, "## 3. Agenda de Repetición Espaciada")
    spaced_repetition: List[Dict[str, str]] = []
    for cells in _parse_markdown_table(agenda_section):
        if len(cells) < 5 or _is_placeholder(cells[0]):
            continue
        spaced_repetition.append(
            {
                "topic": _strip_markdown(cells[0]),
                "last_practice": _strip_markdown(cells[1]),
                "interval": _strip_markdown(cells[2]),
                "next_date": _strip_markdown(cells[3]),
                "status": _strip_markdown(cells[4]),
            }
        )

    log_section = _strip_fenced_blocks(_extract_section(raw, "## 4. Bitácora de Sesiones"))
    recent_sessions: List[Dict[str, Any]] = []
    current_entry: Optional[Dict[str, Any]] = None
    for line in log_section.splitlines():
        heading_match = re.match(r"^###\s+\[(.+?)\]\s*[—-]\s*(.+)$", line.strip())
        if heading_match:
            if current_entry:
                recent_sessions.append(current_entry)
            current_entry = {
                "date": heading_match.group(1).strip(),
                "title": heading_match.group(2).strip(),
                "details": {},
            }
            continue
        if current_entry:
            bullet_match = re.match(r"^- \*\*(.+?):\*\*\s*(.+)$", line.strip())
            if bullet_match:
                key = _strip_markdown(bullet_match.group(1))
                val = _strip_markdown(bullet_match.group(2))
                current_entry["details"][key] = val

    if current_entry:
        recent_sessions.append(current_entry)

    return {
        "spaced_repetition": spaced_repetition,
        "recent_sessions": recent_sessions,
    }


def parse_student_state(student_state_dir: Path) -> Dict[str, Any]:
    """Return full structured student state for the SAIA-HERMES web UI."""
    profile = parse_student_profile(student_state_dir)
    tracking = parse_competency_tracking(student_state_dir)
    history = parse_learning_history(student_state_dir)
    return {
        "profile": profile,
        "competencies": tracking["competencies"],
        "has_real_competencies": tracking["has_real_competencies"],
        "recurrent_errors": tracking["recurrent_errors"],
        "spaced_repetition": history["spaced_repetition"],
        "recent_sessions": history["recent_sessions"],
    }
