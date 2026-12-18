"""Obsidian-style memory vault & knowledge-graph builder for SAIA-HERMES."""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from web.backend.config import WebSettings
from web.backend.saia_parser import parse_skills, parse_student_state


USER_MEM_LIMIT = 1375
AGENT_MEM_LIMIT = 2200
MEM_DELIM = "\n§\n"

_VAULT_WHITELIST: Dict[str, Dict[str, Any]] = {
    "user_memory": {
        "title": "Memoria del Estudiante (USER.md)",
        "group": "Hermes Memory",
        "editable": True,
        "char_limit": USER_MEM_LIMIT,
        "description": "Snapshot breve inyectado al inicio de cada sesión (máx. 1375 caracteres).",
    },
    "agent_memory": {
        "title": "Memoria Operativa (MEMORY.md)",
        "group": "Hermes Memory",
        "editable": True,
        "char_limit": AGENT_MEM_LIMIT,
        "description": "Competencias activas, brechas vigentes y próximo repaso (máx. 2200 caracteres).",
    },
    "student_profile": {
        "title": "Ficha del Estudiante (STUDENT_PROFILE.md)",
        "group": "STUDENT_STATE",
        "editable": True,
        "char_limit": None,
        "description": "Carrera, asignaturas activas, preferencias y observaciones pedagógicas.",
    },
    "competency_tracking": {
        "title": "Matriz de Competencias (COMPETENCY_TRACKING.md)",
        "group": "STUDENT_STATE",
        "editable": True,
        "char_limit": None,
        "description": "Niveles 0–4 verificados, errores recurrentes E1–E5 y metas inmediatas.",
    },
    "learning_history": {
        "title": "Bitácora y Repaso Espaciado (LEARNING_HISTORY.md)",
        "group": "STUDENT_STATE",
        "editable": True,
        "char_limit": None,
        "description": "Agenda de repetición espaciada e historial resumido de sesiones.",
    },
}


def _norm_text(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", text.lower())
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


def _tokens(text: str) -> set[str]:
    return {
        t
        for t in re.findall(r"[a-z0-9]{3,}", _norm_text(text))
        if t not in {"para", "como", "con", "los", "las", "del", "una", "uno", "por", "sobre", "nivel", "tema"}
    }


def _split_memory_entries(raw: str) -> List[str]:
    if not raw.strip():
        return []
    parts = [p.strip() for p in re.split(r"\n?\s*§\s*\n?", raw) if p.strip()]
    return parts


def _doc_path(settings: WebSettings, doc_id: str) -> Path:
    mapping = {
        "user_memory": settings.profile_dir / "memories" / "USER.md",
        "agent_memory": settings.profile_dir / "memories" / "MEMORY.md",
        "student_profile": settings.student_state_dir / "STUDENT_PROFILE.md",
        "competency_tracking": settings.student_state_dir / "COMPETENCY_TRACKING.md",
        "learning_history": settings.student_state_dir / "LEARNING_HISTORY.md",
    }
    if doc_id not in mapping:
        raise KeyError(f"Unknown vault document id: {doc_id}")
    return mapping[doc_id]


def get_hermes_memories(settings: WebSettings) -> Dict[str, Any]:
    """Read USER.md and MEMORY.md from the active Hermes profile."""
    user_path = _doc_path(settings, "user_memory")
    agent_path = _doc_path(settings, "agent_memory")

    user_raw = user_path.read_text(encoding="utf-8") if user_path.exists() else ""
    agent_raw = agent_path.read_text(encoding="utf-8") if agent_path.exists() else ""

    user_entries = [
        {"id": f"user:{idx}", "index": idx, "source": "user_memory", "text": entry, "chars": len(entry)}
        for idx, entry in enumerate(_split_memory_entries(user_raw))
    ]
    agent_entries = [
        {"id": f"agent:{idx}", "index": idx, "source": "agent_memory", "text": entry, "chars": len(entry)}
        for idx, entry in enumerate(_split_memory_entries(agent_raw))
    ]

    return {
        "user_memory": {
            "doc_id": "user_memory",
            "path": str(user_path),
            "chars_used": len(user_raw),
            "char_limit": USER_MEM_LIMIT,
            "entries": user_entries,
            "raw": user_raw,
        },
        "agent_memory": {
            "doc_id": "agent_memory",
            "path": str(agent_path),
            "chars_used": len(agent_raw),
            "char_limit": AGENT_MEM_LIMIT,
            "entries": agent_entries,
            "raw": agent_raw,
        },
    }


def get_vault_documents(settings: WebSettings) -> Dict[str, Any]:
    """List all Obsidian-style vault notes (editable student/memory notes + knowledge)."""
    docs: List[Dict[str, Any]] = []
    for doc_id, meta in _VAULT_WHITELIST.items():
        path = _doc_path(settings, doc_id)
        content = path.read_text(encoding="utf-8") if path.exists() else ""
        docs.append(
            {
                "id": doc_id,
                "title": meta["title"],
                "group": meta["group"],
                "editable": meta["editable"],
                "char_limit": meta["char_limit"],
                "chars_used": len(content),
                "description": meta["description"],
                "path": str(path),
                "content": content,
            }
        )

    # Read-only reference notes from KNOWLEDGE/
    knowledge_dir = settings.repo_root / "KNOWLEDGE"
    if knowledge_dir.exists():
        for kpath in sorted(knowledge_dir.rglob("*.md")):
            if kpath.name.startswith("_") or kpath.name == "INDEX.md":
                continue
            rel = kpath.relative_to(knowledge_dir)
            doc_id = f"knowledge:{rel.as_posix()}"
            content = kpath.read_text(encoding="utf-8")
            first_h = ""
            for line in content.splitlines():
                if line.strip().startswith("# "):
                    first_h = line.strip()[2:].strip()
                    break
            docs.append(
                {
                    "id": doc_id,
                    "title": first_h or kpath.stem,
                    "group": "KNOWLEDGE",
                    "editable": False,
                    "char_limit": None,
                    "chars_used": len(content),
                    "description": f"Documento pilar en KNOWLEDGE/{rel.as_posix()}",
                    "path": f"KNOWLEDGE/{rel.as_posix()}",
                    "content": content,
                }
            )

    memories = get_hermes_memories(settings)
    return {"documents": docs, "memories": memories}


def save_vault_document(settings: WebSettings, doc_id: str, content: str) -> Dict[str, Any]:
    """Safely save content to an editable student/memory note with Hermes char-limit validation."""
    if doc_id not in _VAULT_WHITELIST:
        raise ValueError("Este documento es de solo lectura o no existe en la bóveda.")

    meta = _VAULT_WHITELIST[doc_id]
    limit = meta["char_limit"]
    normalized = content.replace("\r\n", "\n")
    if limit is not None and len(normalized) > limit:
        raise ValueError(
            f"El contenido excede el límite nativo de Hermes ({len(normalized)} / {limit} caracteres)."
        )

    target = _doc_path(settings, doc_id)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(normalized, encoding="utf-8")
    return {
        "saved": True,
        "doc_id": doc_id,
        "chars_used": len(normalized),
        "char_limit": limit,
    }


def delete_memory_entry(settings: WebSettings, source: str, index: int) -> Dict[str, Any]:
    """Delete a specific §-delimited entry from USER.md or MEMORY.md."""
    if source not in {"user_memory", "agent_memory"}:
        raise ValueError("Origen de memoria inválido.")
    target = _doc_path(settings, source)
    raw = target.read_text(encoding="utf-8") if target.exists() else ""
    entries = _split_memory_entries(raw)
    if index < 0 or index >= len(entries):
        raise IndexError("Índice de entrada de memoria fuera de rango.")
    removed = entries.pop(index)
    new_raw = MEM_DELIM.join(entries)
    target.write_text(new_raw, encoding="utf-8")
    return {
        "deleted": True,
        "removed_preview": removed[:80],
        "memories": get_hermes_memories(settings),
    }


def add_memory_entry(settings: WebSettings, source: str, text: str) -> Dict[str, Any]:
    """Append a §-delimited entry to USER.md or MEMORY.md honoring character limits."""
    if source not in {"user_memory", "agent_memory"}:
        raise ValueError("Origen de memoria inválido.")
    cleaned = text.strip().replace("\r\n", "\n")
    if not cleaned:
        raise ValueError("La nota de memoria no puede estar vacía.")
    if "§" in cleaned:
        cleaned = cleaned.replace("§", "-")

    target = _doc_path(settings, source)
    raw = target.read_text(encoding="utf-8") if target.exists() else ""
    entries = _split_memory_entries(raw)
    entries.append(cleaned)
    new_raw = MEM_DELIM.join(entries)
    limit = _VAULT_WHITELIST[source]["char_limit"]
    if limit is not None and len(new_raw) > limit:
        raise ValueError(
            f"No cabe en {source}: {len(new_raw)} / {limit} caracteres. Resume la entrada o elimina una antigua."
        )
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(new_raw, encoding="utf-8")
    return {
        "added": True,
        "memories": get_hermes_memories(settings),
    }


def build_obsidian_graph(settings: WebSettings) -> Dict[str, Any]:
    """Build an Obsidian-style node-and-edge graph across memory, state, skills, and knowledge."""
    student_state = parse_student_state(settings.student_state_dir)
    memories = get_hermes_memories(settings)
    skills_catalog = parse_skills(settings.skills_dir)

    nodes: Dict[str, Dict[str, Any]] = {}
    edges: List[Dict[str, str]] = []
    seen_edges: set[Tuple[str, str, str]] = set()

    def add_node(
        node_id: str,
        label: str,
        group: str,
        *,
        subtitle: str = "",
        summary: str = "",
        doc_id: Optional[str] = None,
        metrics: Optional[Dict[str, Any]] = None,
    ) -> None:
        nodes[node_id] = {
            "id": node_id,
            "label": label,
            "group": group,
            "subtitle": subtitle,
            "summary": summary,
            "doc_id": doc_id,
            "metrics": metrics or {},
        }

    def add_edge(src: str, dst: str, label: str) -> None:
        if src == dst or src not in nodes or dst not in nodes:
            return
        key = (src, dst, label)
        if key not in seen_edges:
            seen_edges.add(key)
            edges.append({"source": src, "target": dst, "label": label})

    profile = student_state["profile"]
    student_label = profile.get("alias") or profile.get("institution_career") or "Estudiante"
    student_summary_parts = [
        f"Carrera: {profile['institution_career']}" if profile.get("institution_career") else "",
        f"Semestre: {profile['semester']}" if profile.get("semester") else "",
        f"Asignaturas: {', '.join(profile['active_subjects'])}" if profile.get("active_subjects") else "",
        f"Meta: {profile['goals']}" if profile.get("goals") else "",
    ]
    add_node(
        "student:root",
        student_label,
        "student",
        subtitle="Perfil Académico",
        summary="\n".join(p for p in student_summary_parts if p) or "Perfil pendiente de diagnóstico.",
        doc_id="student_profile",
    )

    # Subjects from active_subjects & competencies
    subject_node_ids: Dict[str, str] = {}
    all_subject_names = list(profile.get("active_subjects") or [])
    for comp in student_state.get("competencies") or []:
        if not comp.get("is_example") and comp.get("subject"):
            all_subject_names.append(comp["subject"])

    for sub in all_subject_names:
        norm_s = _norm_text(sub)
        if norm_s not in subject_node_ids:
            sid = f"subject:{len(subject_node_ids)}"
            subject_node_ids[norm_s] = sid
            add_node(
                sid,
                sub,
                "subject",
                subtitle="Asignatura",
                summary=f"Asignatura activa registrada para {student_label}.",
                doc_id="competency_tracking",
            )
            add_edge("student:root", sid, "cursa")

    # Observations
    for idx, obs in enumerate(profile.get("observations") or []):
        oid = f"obs:{idx}"
        add_node(
            oid,
            obs[:42] + ("…" if len(obs) > 42 else ""),
            "observation",
            subtitle="Observación pedagógica",
            summary=obs,
            doc_id="student_profile",
        )
        add_edge("student:root", oid, "observación")

    # Competencies
    comp_node_ids: List[Tuple[str, str]] = []
    for idx, comp in enumerate(student_state.get("competencies") or []):
        if comp.get("is_example"):
            continue
        cid = f"comp:{idx}"
        lvl = comp.get("level", 0)
        add_node(
            cid,
            comp["competency"],
            "competency",
            subtitle=f"Nivel {lvl}/4 · {comp.get('status', '')}",
            summary=f"Asignatura: {comp['subject']}\nEvidencia: {comp.get('evidence', '—')}\nFecha: {comp.get('last_review', '—')}",
            doc_id="competency_tracking",
            metrics={"level": lvl},
        )
        comp_node_ids.append((cid, f"{comp['subject']} {comp['competency']}"))
        sub_id = subject_node_ids.get(_norm_text(comp["subject"]))
        add_edge(sub_id or "student:root", cid, f"nivel {lvl}")

    # Recurrent errors
    err_node_ids: List[Tuple[str, str]] = []
    for idx, err in enumerate(student_state.get("recurrent_errors") or []):
        eid = f"err:{idx}"
        add_node(
            eid,
            f"{err['code']}: {err['description'][:36]}{'…' if len(err['description']) > 36 else ''}",
            "error",
            subtitle=f"Error {err['code']} · {err['status']}",
            summary=f"{err['description']}\nEstrategia: {err.get('strategy', '—')}",
            doc_id="competency_tracking",
        )
        err_node_ids.append((eid, f"{err['subject']} {err['description']}"))
        sub_id = subject_node_ids.get(_norm_text(err.get("subject", "")))
        if sub_id:
            add_edge(sub_id, eid, "brecha activa")
        elif comp_node_ids:
            add_edge(comp_node_ids[0][0], eid, "brecha activa")
        else:
            add_edge("student:root", eid, "brecha activa")

    # Immediate goals & spaced repetition
    goal_items = list(student_state.get("immediate_goals") or [])
    for idx, g in enumerate(goal_items):
        gid = f"goal:{idx}"
        add_node(
            gid,
            g[:40] + ("…" if len(g) > 40 else ""),
            "goal",
            subtitle="Meta inmediata",
            summary=g,
            doc_id="competency_tracking",
        )
        target_anchor = comp_node_ids[0][0] if comp_node_ids else "student:root"
        add_edge(target_anchor, gid, "siguiente paso")

    for idx, rep in enumerate(student_state.get("spaced_repetition") or []):
        rid = f"rep:{idx}"
        add_node(
            rid,
            rep["topic"],
            "goal",
            subtitle=f"Repaso: {rep['next_date']}",
            summary=f"Última práctica: {rep['last_practice']} · Intervalo: {rep['interval']} · Estado: {rep['status']}",
            doc_id="learning_history",
        )
        add_edge("student:root", rid, "repaso espaciado")

    # Hermes native memories (USER.md + MEMORY.md § blocks)
    mem_nodes: List[Tuple[str, str]] = []
    for source_key, group_label in (("user_memory", "USER.md"), ("agent_memory", "MEMORY.md")):
        for entry in memories[source_key]["entries"]:
            mid = f"mem:{entry['id']}"
            txt = entry["text"]
            title = txt.split(":", 1)[0][:36] if ":" in txt[:36] else txt[:36]
            if len(txt) > len(title):
                title = title.rstrip() + "…"
            add_node(
                mid,
                title,
                "memory",
                subtitle=f"Memoria {group_label} ({entry['chars']} chars)",
                summary=txt,
                doc_id=source_key,
                metrics={"chars": entry["chars"]},
            )
            mem_nodes.append((mid, txt))
            add_edge("student:root", mid, f"recuerdo {group_label}")

    # Cross-link memory blocks with matching subjects/competencies/errors
    for mid, mtext in mem_nodes:
        mtoks = _tokens(mtext)
        for norm_s, sid in subject_node_ids.items():
            if mtoks & _tokens(norm_s):
                add_edge(mid, sid, "referencia")
        for cid, ctext in comp_node_ids:
            if len(mtoks & _tokens(ctext)) >= 2:
                add_edge(mid, cid, "respalda")
        for eid, etext in err_node_ids:
            if mtoks & _tokens(etext):
                add_edge(mid, eid, "registra")

    # Match relevant skills from the student's context (plus related_skills)
    context_blob = " ".join(
        [
            profile.get("institution_career", ""),
            " ".join(all_subject_names),
            " ".join(profile.get("observations") or []),
            " ".join(goal_items),
            " ".join(t for _, t in err_node_ids),
            " ".join(t for _, t in mem_nodes),
        ]
    )
    context_toks = _tokens(context_blob)

    flat_skills: Dict[str, Dict[str, Any]] = {}
    for area in skills_catalog.get("areas") or []:
        if area.get("root_skill"):
            flat_skills[area["root_skill"]["name"]] = area["root_skill"]
        for sk in area.get("skills") or []:
            flat_skills[sk["name"]] = sk

    # Keyword bridge for Spanish academic terms -> skill slugs
    spanish_skill_hints = {
        "fisica": "physics",
        "mecanica": "mechanics",
        "termodinamica": "thermodynamics",
        "electromagnetismo": "electromagnetism",
        "ondas": "waves",
        "calculo": "calculus",
        "algebra": "algebra",
        "trigonometria": "algebra",
        "vectores": "linear-algebra",
        "estadistica": "probability-statistics",
        "probabilidad": "probability-statistics",
        "quimica": "general-chemistry",
        "programacion": "programming-fundamentals",
        "algoritmos": "algorithms",
        "sistemas": "systems-engineering",
        "datos": "databases",
        "tesis": "thesis-projects",
        "investigacion": "research-methodology",
    }

    matched_skill_names: set[str] = set()
    for tok in context_toks:
        if tok in spanish_skill_hints and spanish_skill_hints[tok] in flat_skills:
            matched_skill_names.add(spanish_skill_hints[tok])

    for sname, sk in flat_skills.items():
        skill_toks = _tokens(f"{sname} {sk.get('title', '')} {sk.get('description', '')} {' '.join(sk.get('tags') or [])}")
        if len(context_toks & skill_toks) >= 2:
            matched_skill_names.add(sname)

    # Fallback: if student has no matches yet, highlight the 6 root domain skills
    if not matched_skill_names:
        matched_skill_names = {
            area["root_skill"]["name"]
            for area in (skills_catalog.get("areas") or [])
            if area.get("root_skill")
        }

    # Cap matched skills + 1-hop related_skills to keep graph readable
    selected_skills = sorted(matched_skill_names)[:8]
    for sname in selected_skills:
        sk = flat_skills[sname]
        sk_id = f"skill:{sname}"
        add_node(
            sk_id,
            sname,
            "skill",
            subtitle=f"Especialización ({sk['area']})",
            summary=sk.get("description", ""),
        )
        # Connect to matching subject or student
        connected = False
        stoks = _tokens(f"{sname} {sk.get('title', '')} {sk.get('description', '')}")
        for norm_s, sid in subject_node_ids.items():
            if stoks & _tokens(norm_s):
                add_edge(sid, sk_id, "especialización")
                connected = True
        for eid, etext in err_node_ids:
            if stoks & _tokens(etext):
                add_edge(eid, sk_id, "reforzar con")
                connected = True
        if not connected:
            add_edge("student:root", sk_id, "área vinculada")

    # Cross-link related skills present in the graph
    for sname in selected_skills:
        sk = flat_skills[sname]
        for rel_name in sk.get("related_skills") or []:
            if f"skill:{rel_name}" in nodes:
                add_edge(f"skill:{sname}", f"skill:{rel_name}", "relacionada")

    # Link matching KNOWLEDGE pillars
    knowledge_dir = settings.repo_root / "KNOWLEDGE"
    if knowledge_dir.exists():
        for kpath in sorted(knowledge_dir.rglob("*.md")):
            if kpath.name.startswith("_") or kpath.name == "INDEX.md":
                continue
            rel = kpath.relative_to(knowledge_dir)
            parts = rel.parts
            if len(parts) >= 2 and f"skill:{parts[1]}" in nodes:
                kid = f"knowledge:{rel.as_posix()}"
                add_node(
                    kid,
                    kpath.stem.replace("-", " ").title(),
                    "knowledge",
                    subtitle=f"KNOWLEDGE/{rel.as_posix()}",
                    summary=f"Documento pilar de teoría, ejemplos verificados y errores frecuentes en {parts[1]}.",
                    doc_id=f"knowledge:{rel.as_posix()}",
                )
                add_edge(f"skill:{parts[1]}", kid, "pilar teórico")

    return {
        "nodes": list(nodes.values()),
        "edges": edges,
        "stats": {
            "total_nodes": len(nodes),
            "total_edges": len(edges),
            "user_memory_chars": memories["user_memory"]["chars_used"],
            "agent_memory_chars": memories["agent_memory"]["chars_used"],
        },
    }
