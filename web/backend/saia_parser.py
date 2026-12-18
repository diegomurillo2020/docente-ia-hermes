"""Read-only parsers for SAIA-HERMES markdown knowledge & student-state files.

Supports both the structured repository templates and concise real-world
student-state notes written dynamically by the agent during tutoring sessions.
"""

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
    "no especificado",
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


def _parse_markdown_table(section_text: str) -> tuple[List[str], List[List[str]]]:
    """Parse markdown table header and data rows."""
    table_lines: List[str] = []
    for line in section_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            table_lines.append(stripped)
        elif table_lines:
            break

    if len(table_lines) < 3:
        return [], []

    headers = [c.strip().lower() for c in table_lines[0].strip("|").split("|")]
    rows: List[List[str]] = []
    for row_line in table_lines[2:]:
        cells = [c.strip() for c in row_line.strip("|").split("|")]
        rows.append(cells)
    return headers, rows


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


def _split_sections(raw: str) -> List[tuple[str, str]]:
    """Split a markdown document into (heading, body) pairs for every '## ' section."""
    sections: List[tuple[str, str]] = []
    current_heading = ""
    current_lines: List[str] = []
    for line in raw.splitlines():
        stripped = line.strip()
        if stripped.startswith("## "):
            if current_heading or current_lines:
                sections.append((current_heading, "\n".join(current_lines)))
            current_heading = stripped[3:].strip()
            current_lines = []
        else:
            current_lines.append(line)
    if current_heading or current_lines:
        sections.append((current_heading, "\n".join(current_lines)))
    return sections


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
    _, rows = _parse_markdown_table(section)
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
    """Parse STUDENT_STATE/STUDENT_PROFILE.md (template or agent-authored format)."""
    profile_path = student_state_dir / "STUDENT_PROFILE.md"
    profile: Dict[str, Any] = {
        "alias": "",
        "institution_career": "",
        "semester": "",
        "active_subjects": [],
        "goals": "",
        "preferences": {},
        "observations": [],
        "raw_fields": {},
        "is_template": True,
    }
    if not profile_path.exists():
        return profile

    raw = profile_path.read_text(encoding="utf-8")
    ficha_section = _extract_section(raw, "## 1. Ficha del Estudiante")
    parse_target = ficha_section or _split_sections(raw)[0][1]

    active_subjects: List[str] = []
    preferences: Dict[str, str] = {}
    observations: List[str] = []
    in_subjects = False
    in_prefs = False

    field_aliases = {
        "identificador / alias académico": "alias",
        "alias": "alias",
        "nombre": "alias",
        "estudiante": "alias",
        "institución y carrera": "institution_career",
        "carrera": "institution_career",
        "ciclo / semestre actual": "semester",
        "semestre/ano": "semester",
        "semestre/año": "semester",
        "semestre": "semester",
        "metas académicas vigentes": "goals",
        "meta": "goals",
        "metas": "goals",
    }

    for raw_line in parse_target.splitlines():
        stripped = raw_line.strip()
        if not stripped or stripped == "---":
            continue

        # Support `- **Label:** value` and `- Label: value`
        kv_match = re.match(r"^- \*\*(.+?):\*\*\s*(.*)$", raw_line) or re.match(r"^- ([^:\n]{2,50}):\s*(.*)$", raw_line)
        if kv_match:
            label = kv_match.group(1).strip()
            value = kv_match.group(2).strip()
            norm_label = label.lower()
            in_subjects = norm_label.startswith("asignaturas activas")
            in_prefs = norm_label.startswith("preferencias de interacción")

            if norm_label in field_aliases:
                key = field_aliases[norm_label]
                if not _is_placeholder(value):
                    profile[key] = _strip_markdown(value)
                    profile["raw_fields"][label] = _strip_markdown(value)
            elif norm_label in {"asignatura activa", "asignaturas", "materia activa"}:
                if not _is_placeholder(value):
                    active_subjects.append(_strip_markdown(value))
                    profile["raw_fields"][label] = _strip_markdown(value)
            elif norm_label in {"modalidad preferida", "preferencias"}:
                if not _is_placeholder(value):
                    preferences[label] = _strip_markdown(value)
            elif not in_subjects and not in_prefs and value and not _is_placeholder(value):
                profile["raw_fields"][label] = _strip_markdown(value)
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

    # Parse any ## Observaciones... section if present
    for heading, body in _split_sections(raw):
        if "observacion" in heading.lower():
            for line in body.splitlines():
                m = re.match(r"^\s*[-*]\s+(.+)$", line)
                if m and not _is_placeholder(m.group(1)):
                    observations.append(_strip_markdown(m.group(1)))

    profile["active_subjects"] = active_subjects
    profile["preferences"] = preferences
    profile["observations"] = observations

    has_real_data = any(
        [
            profile["alias"],
            profile["institution_career"],
            profile["semester"],
            profile["active_subjects"],
            profile["goals"],
            profile["observations"],
            profile["preferences"],
        ]
    )
    profile["is_template"] = not has_real_data
    return profile


def _parse_level_value(raw_level: str) -> tuple[int, str]:
    clean = _strip_markdown(raw_level)
    m = re.search(r"\b([0-4])\b", clean)
    level = int(m.group(1)) if m else 0
    rest = re.sub(r"^\d+\s*[—–-]?\s*", "", clean).strip()
    return max(0, min(4, level)), rest


def parse_competency_tracking(student_state_dir: Path) -> Dict[str, Any]:
    """Parse competencies (0-4), recurrent errors (E1-E5), and immediate goals."""
    tracking_path = student_state_dir / "COMPETENCY_TRACKING.md"
    if not tracking_path.exists():
        return {
            "competencies": [],
            "recurrent_errors": [],
            "immediate_goals": [],
            "has_real_competencies": False,
        }

    raw = tracking_path.read_text(encoding="utf-8")
    sections = _split_sections(raw)

    competencies: List[Dict[str, Any]] = []
    recurrent_errors: List[Dict[str, Any]] = []
    immediate_goals: List[str] = []

    for heading, body in sections:
        lower_h = heading.lower()

        if "escala de referencia" in lower_h or "qué sincronizar" in lower_h:
            continue

        # 1) Recurrent errors section (table OR bullet list)
        if "errores recurrentes" in lower_h:
            _, rows = _parse_markdown_table(body)
            if rows:
                for cells in rows:
                    if len(cells) < 8 or (_is_placeholder(cells[0]) and _is_placeholder(cells[4])):
                        continue
                    freq_text = _strip_markdown(cells[5])
                    freq = int(re.search(r"\d+", freq_text).group(0)) if re.search(r"\d+", freq_text) else 1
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
            else:
                for idx, line in enumerate(body.splitlines(), start=1):
                    m = re.match(r"^\s*[-*]\s+(.+)$", line)
                    if not m or _is_placeholder(m.group(1)):
                        continue
                    text = _strip_markdown(m.group(1))
                    code_m = re.search(r"\b(E[1-5])\b", text)
                    code = code_m.group(1) if code_m else "E1"
                    recurrent_errors.append(
                        {
                            "id": f"ERR-{idx:02d}",
                            "detected_at": "Reciente",
                            "subject": competencies[0]["subject"] if competencies else "General",
                            "code": code,
                            "description": text,
                            "frequency": 1,
                            "strategy": "Nivelación activa",
                            "status": "Activo",
                        }
                    )
            continue

        # 2) Immediate goals section
        if "meta" in lower_h or "próxima" in lower_h or "proxima" in lower_h:
            for line in body.splitlines():
                m = re.match(r"^\s*[-*]\s+(.+)$", line)
                if m and not _is_placeholder(m.group(1)):
                    immediate_goals.append(_strip_markdown(m.group(1)))
            continue

        # 3) Competency tables (either full 7-column template or 4-column per-subject table)
        headers, rows = _parse_markdown_table(body)
        if not rows:
            continue

        if len(headers) >= 7:
            for cells in rows:
                if len(cells) < 7:
                    continue
                subject_raw = cells[0]
                is_example = "ejemplo" in subject_raw.lower() and "plantilla" in subject_raw.lower()
                level, level_label = _parse_level_value(cells[2])
                competencies.append(
                    {
                        "subject": _strip_markdown(subject_raw),
                        "competency": _strip_markdown(cells[1]),
                        "level": level,
                        "status": _strip_markdown(cells[3]) or level_label,
                        "evidence": _strip_markdown(cells[4]),
                        "last_review": _strip_markdown(cells[5]),
                        "next_review": _strip_markdown(cells[6]),
                        "is_example": is_example,
                    }
                )
        elif len(headers) >= 3 and any("competencia" in h for h in headers):
            subject_title = heading.strip() or "Asignatura"
            for cells in rows:
                if len(cells) < 3 or _is_placeholder(cells[0]):
                    continue
                level, level_label = _parse_level_value(cells[1])
                evidence = _strip_markdown(cells[2]) if len(cells) >= 3 else "—"
                date_str = _strip_markdown(cells[3]) if len(cells) >= 4 else "—"
                competencies.append(
                    {
                        "subject": subject_title,
                        "competency": _strip_markdown(cells[0]),
                        "level": level,
                        "status": level_label or f"Nivel {level}",
                        "evidence": evidence,
                        "last_review": date_str,
                        "next_review": "—",
                        "is_example": False,
                    }
                )

    real_competencies = [c for c in competencies if not c["is_example"]]
    return {
        "competencies": real_competencies if real_competencies else competencies,
        "recurrent_errors": recurrent_errors,
        "immediate_goals": immediate_goals,
        "has_real_competencies": bool(real_competencies),
    }


def parse_learning_history(student_state_dir: Path) -> Dict[str, Any]:
    """Parse spaced repetition queue and session log entries from LEARNING_HISTORY.md."""
    history_path = student_state_dir / "LEARNING_HISTORY.md"
    if not history_path.exists():
        return {"spaced_repetition": [], "recent_sessions": []}

    raw = history_path.read_text(encoding="utf-8")
    agenda_section = _extract_section(raw, "## 3. Agenda de Repetición Espaciada")
    _, rows = _parse_markdown_table(agenda_section)
    spaced_repetition: List[Dict[str, str]] = []
    for cells in rows:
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
        "immediate_goals": tracking["immediate_goals"],
        "spaced_repetition": history["spaced_repetition"],
        "recent_sessions": history["recent_sessions"],
    }
