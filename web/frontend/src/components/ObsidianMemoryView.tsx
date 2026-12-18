import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  ArrowUpRight,
  BookOpen,
  Brain,
  Check,
  Edit3,
  Eye,
  FileText,
  Network,
  Plus,
  RefreshCw,
  RotateCcw,
  Save,
  Search,
  Trash2,
  ZoomIn,
  ZoomOut,
} from "lucide-react";
import { api } from "../services/api";
import type {
  GraphData,
  GraphNode,
  GraphNodeGroup,
  VaultDocument,
  VaultResponse,
} from "../types/api";
import { MarkdownMessage } from "./MarkdownMessage";

interface ObsidianMemoryViewProps {
  initialDocId?: string | null;
  onDataChanged: () => void;
}

const GROUP_META: Record<GraphNodeGroup, { label: string; color: string }> = {
  student: { label: "Estudiante", color: "#c96b45" },
  memory: { label: "Memoria §", color: "#d19a47" },
  subject: { label: "Asignaturas", color: "#5b8def" },
  competency: { label: "Competencias", color: "#5b9a7a" },
  error: { label: "Errores E1–E5", color: "#c85a53" },
  goal: { label: "Metas / Repaso", color: "#9b7bd1" },
  observation: { label: "Observaciones", color: "#57a7b3" },
  skill: { label: "Skills", color: "#7d94b5" },
  knowledge: { label: "Knowledge", color: "#8ba870" },
};

interface SimNode extends GraphNode {
  x: number;
  y: number;
  vx: number;
  vy: number;
  radius: number;
}

export function ObsidianMemoryView({
  initialDocId,
  onDataChanged,
}: ObsidianMemoryViewProps) {
  const [subMode, setSubMode] = useState<"graph" | "vault">(
    initialDocId ? "vault" : "graph"
  );
  const [graph, setGraph] = useState<GraphData | null>(null);
  const [vault, setVault] = useState<VaultResponse | null>(null);
  const [loading, setLoading] = useState(true);

  // Graph interaction state
  const [searchQuery, setSearchQuery] = useState("");
  const [hiddenGroups, setHiddenGroups] = useState<Set<GraphNodeGroup>>(new Set());
  const [selectedNodeId, setSelectedNodeId] = useState<string | null>("student:root");
  const [hoveredNodeId, setHoveredNodeId] = useState<string | null>(null);
  const [zoom, setZoom] = useState(1);

  // Vault editor state
  const [activeDocId, setActiveDocId] = useState<string>(initialDocId || "user_memory");
  const [editorMode, setEditorMode] = useState<"cards" | "edit" | "preview">("cards");
  const [draftContent, setDraftContent] = useState("");
  const [newEntryText, setNewEntryText] = useState("");
  const [saving, setSaving] = useState(false);
  const [notice, setNotice] = useState<{ kind: "ok" | "err"; text: string } | null>(null);

  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const simNodesRef = useRef<SimNode[]>([]);
  const transformRef = useRef({ panX: 0, panY: 0, zoom: 1 });
  const dragRef = useRef<{
    type: "pan" | "node" | null;
    nodeId?: string;
    startX: number;
    startY: number;
    origPanX: number;
    origPanY: number;
    moved: boolean;
  }>({ type: null, startX: 0, startY: 0, origPanX: 0, origPanY: 0, moved: false });

  const loadAll = useCallback(async () => {
    setLoading(true);
    try {
      const [g, v] = await Promise.all([api.getGraph(), api.getVault()]);
      setGraph(g);
      setVault(v);
    } catch (err) {
      setNotice({
        kind: "err",
        text: err instanceof Error ? err.message : "Error cargando memoria y grafo.",
      });
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void loadAll();
  }, [loadAll]);

  useEffect(() => {
    if (initialDocId) {
      setActiveDocId(initialDocId);
      setSubMode("vault");
    }
  }, [initialDocId]);

  const activeDoc: VaultDocument | undefined = useMemo(
    () => vault?.documents.find((d) => d.id === activeDocId) ?? vault?.documents[0],
    [vault, activeDocId]
  );

  useEffect(() => {
    if (!activeDoc) return;
    setDraftContent(activeDoc.content);
    if (activeDoc.id === "user_memory" || activeDoc.id === "agent_memory") {
      setEditorMode((prev) => (prev === "edit" || prev === "preview" ? prev : "cards"));
    } else {
      setEditorMode("preview");
    }
    setNotice(null);
  }, [activeDoc]);

  // Filtered graph nodes & edges
  const visibleGraph = useMemo(() => {
    if (!graph) return { nodes: [], edges: [] };
    const q = searchQuery.trim().toLowerCase();
    const nodes = graph.nodes.filter((n) => {
      if (hiddenGroups.has(n.group)) return false;
      if (!q) return true;
      return (
        n.label.toLowerCase().includes(q) ||
        n.subtitle.toLowerCase().includes(q) ||
        n.summary.toLowerCase().includes(q)
      );
    });
    const visibleIds = new Set(nodes.map((n) => n.id));
    const edges = graph.edges.filter(
      (e) => visibleIds.has(e.source) && visibleIds.has(e.target)
    );
    return { nodes, edges };
  }, [graph, hiddenGroups, searchQuery]);

  // Initialize node physics positions when visible graph changes
  useEffect(() => {
    const prevMap = new Map(simNodesRef.current.map((n) => [n.id, n]));
    const count = Math.max(visibleGraph.nodes.length, 1);
    simNodesRef.current = visibleGraph.nodes.map((node, idx) => {
      const existing = prevMap.get(node.id);
      if (existing) {
        return { ...node, x: existing.x, y: existing.y, vx: 0, vy: 0, radius: existing.radius };
      }
      if (node.id === "student:root") {
        return { ...node, x: 0, y: 0, vx: 0, vy: 0, radius: 22 };
      }
      const angle = (idx / count) * Math.PI * 2;
      const dist = node.group === "skill" || node.group === "knowledge" ? 210 : 125 + (idx % 3) * 35;
      return {
        ...node,
        x: Math.cos(angle) * dist,
        y: Math.sin(angle) * dist,
        vx: 0,
        vy: 0,
        radius: node.group === "subject" || node.group === "competency" ? 14 : 10,
      };
    });
  }, [visibleGraph.nodes]);

  // Force simulation & Canvas renderer
  useEffect(() => {
    if (subMode !== "graph") return;
    const canvas = canvasRef.current;
    if (!canvas) return;

    let animId = 0;
    let tick = 0;

    const stepAndDraw = () => {
      const rect = canvas.getBoundingClientRect();
      const dpr = window.devicePixelRatio || 1;
      if (canvas.width !== Math.round(rect.width * dpr) || canvas.height !== Math.round(rect.height * dpr)) {
        canvas.width = Math.round(rect.width * dpr);
        canvas.height = Math.round(rect.height * dpr);
      }

      const ctx = canvas.getContext("2d");
      if (!ctx) return;

      const sNodes = simNodesRef.current;
      const nodeMap = new Map(sNodes.map((n) => [n.id, n]));

      // Run damped physics for the first ~140 frames so graph settles gracefully
      if (tick < 140 && sNodes.length > 1) {
        for (let i = 0; i < sNodes.length; i += 1) {
          const a = sNodes[i];
          for (let j = i + 1; j < sNodes.length; j += 1) {
            const b = sNodes[j];
            const dx = b.x - a.x;
            const dy = b.y - a.y;
            const distSq = dx * dx + dy * dy + 1;
            const dist = Math.sqrt(distSq);
            const repulse = 2600 / distSq;
            const fx = (dx / dist) * repulse;
            const fy = (dy / dist) * repulse;
            if (a.id !== "student:root") {
              a.vx -= fx;
              a.vy -= fy;
            }
            if (b.id !== "student:root") {
              b.vx += fx;
              b.vy += fy;
            }
          }
          // Gentle gravity to center
          if (a.id !== "student:root") {
            a.vx -= a.x * 0.004;
            a.vy -= a.y * 0.004;
          }
        }

        for (const edge of visibleGraph.edges) {
          const a = nodeMap.get(edge.source);
          const b = nodeMap.get(edge.target);
          if (!a || !b) continue;
          const dx = b.x - a.x;
          const dy = b.y - a.y;
          const dist = Math.sqrt(dx * dx + dy * dy) || 1;
          const targetLen = 115;
          const force = (dist - targetLen) * 0.018;
          const fx = (dx / dist) * force;
          const fy = (dy / dist) * force;
          if (a.id !== "student:root") {
            a.vx += fx;
            a.vy += fy;
          }
          if (b.id !== "student:root") {
            b.vx -= fx;
            b.vy -= fy;
          }
        }

        for (const n of sNodes) {
          if (dragRef.current.type === "node" && dragRef.current.nodeId === n.id) continue;
          if (n.id === "student:root") continue;
          n.vx *= 0.82;
          n.vy *= 0.82;
          n.x += n.vx;
          n.y += n.vy;
        }
        tick += 1;
      }

      // Draw
      const isLight = document.documentElement.getAttribute("data-theme") === "light";
      ctx.save();
      ctx.scale(dpr, dpr);
      ctx.clearRect(0, 0, rect.width, rect.height);

      // Subtle dot grid like Obsidian canvas
      const { panX, panY, zoom: z } = transformRef.current;
      const cx = rect.width / 2 + panX;
      const cy = rect.height / 2 + panY;

      const focusId = hoveredNodeId || selectedNodeId;
      const connectedSet = new Set<string>();
      if (focusId) {
        connectedSet.add(focusId);
        for (const e of visibleGraph.edges) {
          if (e.source === focusId) connectedSet.add(e.target);
          if (e.target === focusId) connectedSet.add(e.source);
        }
      }

      ctx.translate(cx, cy);
      ctx.scale(z, z);

      // Edges
      for (const edge of visibleGraph.edges) {
        const a = nodeMap.get(edge.source);
        const b = nodeMap.get(edge.target);
        if (!a || !b) continue;
        const isHighlighted =
          focusId && (edge.source === focusId || edge.target === focusId);

        ctx.beginPath();
        ctx.moveTo(a.x, a.y);
        ctx.lineTo(b.x, b.y);
        if (isHighlighted) {
          ctx.strokeStyle = isLight ? "rgba(179, 82, 45, 0.72)" : "rgba(201, 107, 69, 0.78)";
          ctx.lineWidth = 1.8 / z;
        } else {
          ctx.strokeStyle = focusId
            ? isLight
              ? "rgba(30, 30, 28, 0.08)"
              : "rgba(236, 232, 223, 0.06)"
            : isLight
            ? "rgba(30, 30, 28, 0.18)"
            : "rgba(236, 232, 223, 0.16)";
          ctx.lineWidth = 1.1 / z;
        }
        ctx.stroke();

        if (isHighlighted && edge.label) {
          const mx = (a.x + b.x) / 2;
          const my = (a.y + b.y) / 2;
          ctx.font = `${10 / Math.max(z, 0.85)}px "IBM Plex Sans", system-ui, sans-serif`;
          ctx.fillStyle = isLight ? "#5c5952" : "#b8b2a6";
          ctx.textAlign = "center";
          ctx.fillText(edge.label, mx, my - 4 / z);
        }
      }

      // Nodes
      for (const node of sNodes) {
        const isDimmed = Boolean(focusId && !connectedSet.has(node.id));
        const isSelected = node.id === selectedNodeId;
        const isHovered = node.id === hoveredNodeId;
        const color = GROUP_META[node.group]?.color || "#8b8b8b";

        ctx.globalAlpha = isDimmed ? 0.22 : 1;
        ctx.beginPath();
        ctx.arc(node.x, node.y, node.radius, 0, Math.PI * 2);
        ctx.fillStyle = color;
        ctx.fill();

        if (isSelected || isHovered) {
          ctx.lineWidth = 2.5 / z;
          ctx.strokeStyle = isLight ? "#1e1e1c" : "#ece8df";
          ctx.stroke();
        }

        // Label
        ctx.font = `${isSelected || node.id === "student:root" ? "600" : "500"} ${
          11.5 / Math.max(z, 0.9)
        }px "IBM Plex Sans", system-ui, sans-serif`;
        ctx.fillStyle = isLight ? "#1e1e1c" : "#e6e1d7";
        ctx.textAlign = "center";
        ctx.fillText(node.label, node.x, node.y + node.radius + 14 / z);
      }

      ctx.restore();
      animId = window.requestAnimationFrame(stepAndDraw);
    };

    animId = window.requestAnimationFrame(stepAndDraw);
    return () => window.cancelAnimationFrame(animId);
  }, [subMode, visibleGraph, hoveredNodeId, selectedNodeId]);

  const screenToWorld = (clientX: number, clientY: number) => {
    const canvas = canvasRef.current;
    if (!canvas) return { wx: 0, wy: 0 };
    const rect = canvas.getBoundingClientRect();
    const { panX, panY, zoom: z } = transformRef.current;
    const wx = (clientX - rect.left - rect.width / 2 - panX) / z;
    const wy = (clientY - rect.top - rect.height / 2 - panY) / z;
    return { wx, wy };
  };

  const findNodeAt = (wx: number, wy: number): SimNode | undefined => {
    for (let i = simNodesRef.current.length - 1; i >= 0; i -= 1) {
      const n = simNodesRef.current[i];
      const dx = wx - n.x;
      const dy = wy - n.y;
      if (dx * dx + dy * dy <= (n.radius + 6) * (n.radius + 6)) {
        return n;
      }
    }
    return undefined;
  };

  const handlePointerDown = (e: React.PointerEvent<HTMLCanvasElement>) => {
    const { wx, wy } = screenToWorld(e.clientX, e.clientY);
    const hit = findNodeAt(wx, wy);
    dragRef.current = {
      type: hit ? "node" : "pan",
      nodeId: hit?.id,
      startX: e.clientX,
      startY: e.clientY,
      origPanX: transformRef.current.panX,
      origPanY: transformRef.current.panY,
      moved: false,
    };
  };

  const handlePointerMove = (e: React.PointerEvent<HTMLCanvasElement>) => {
    const d = dragRef.current;
    if (d.type === "pan") {
      const dx = e.clientX - d.startX;
      const dy = e.clientY - d.startY;
      if (Math.abs(dx) > 3 || Math.abs(dy) > 3) d.moved = true;
      transformRef.current.panX = d.origPanX + dx;
      transformRef.current.panY = d.origPanY + dy;
      return;
    }
    if (d.type === "node" && d.nodeId) {
      d.moved = true;
      const { wx, wy } = screenToWorld(e.clientX, e.clientY);
      const target = simNodesRef.current.find((n) => n.id === d.nodeId);
      if (target) {
        target.x = wx;
        target.y = wy;
        target.vx = 0;
        target.vy = 0;
      }
      return;
    }
    const { wx, wy } = screenToWorld(e.clientX, e.clientY);
    const hit = findNodeAt(wx, wy);
    setHoveredNodeId(hit?.id ?? null);
  };

  const handlePointerUp = (e: React.PointerEvent<HTMLCanvasElement>) => {
    const d = dragRef.current;
    if (!d.moved) {
      const { wx, wy } = screenToWorld(e.clientX, e.clientY);
      const hit = findNodeAt(wx, wy);
      if (hit) setSelectedNodeId(hit.id);
    }
    dragRef.current.type = null;
  };

  const handleWheel = (e: React.WheelEvent<HTMLCanvasElement>) => {
    e.preventDefault();
    const factor = e.deltaY < 0 ? 1.12 : 0.89;
    const nextZoom = Math.min(2.6, Math.max(0.45, transformRef.current.zoom * factor));
    transformRef.current.zoom = nextZoom;
    setZoom(nextZoom);
  };

  const resetCamera = () => {
    transformRef.current = { panX: 0, panY: 0, zoom: 1 };
    setZoom(1);
  };

  const toggleGroup = (g: GraphNodeGroup) => {
    setHiddenGroups((prev) => {
      const next = new Set(prev);
      if (next.has(g)) next.delete(g);
      else next.add(g);
      return next;
    });
  };

  const selectedNode = useMemo(
    () => graph?.nodes.find((n) => n.id === selectedNodeId) ?? null,
    [graph, selectedNodeId]
  );

  const selectedLinks = useMemo(() => {
    if (!graph || !selectedNode) return [];
    const nodeMap = new Map(graph.nodes.map((n) => [n.id, n]));
    const out: { node: GraphNode; relation: string }[] = [];
    for (const e of graph.edges) {
      if (e.source === selectedNode.id && nodeMap.has(e.target)) {
        out.push({ node: nodeMap.get(e.target)!, relation: e.label });
      } else if (e.target === selectedNode.id && nodeMap.has(e.source)) {
        out.push({ node: nodeMap.get(e.source)!, relation: `← ${e.label}` });
      }
    }
    return out;
  }, [graph, selectedNode]);

  const handleSaveDoc = async () => {
    if (!activeDoc || !activeDoc.editable) return;
    setSaving(true);
    setNotice(null);
    try {
      await api.saveVaultDoc(activeDoc.id, draftContent);
      setNotice({ kind: "ok", text: "Nota guardada correctamente." });
      await loadAll();
      onDataChanged();
    } catch (err) {
      setNotice({
        kind: "err",
        text: err instanceof Error ? err.message : "No se pudo guardar la nota.",
      });
    } finally {
      setSaving(false);
    }
  };

  const handleAddMemoryEntry = async () => {
    if (
      (activeDocId !== "user_memory" && activeDocId !== "agent_memory") ||
      !newEntryText.trim()
    ) {
      return;
    }
    setSaving(true);
    setNotice(null);
    try {
      await api.addMemoryEntry(activeDocId, newEntryText.trim());
      setNewEntryText("");
      setNotice({ kind: "ok", text: "Recuerdo añadido a la memoria de Hermes." });
      await loadAll();
      onDataChanged();
    } catch (err) {
      setNotice({
        kind: "err",
        text: err instanceof Error ? err.message : "No se pudo añadir el recuerdo.",
      });
    } finally {
      setSaving(false);
    }
  };

  const handleDeleteMemoryEntry = async (
    source: "user_memory" | "agent_memory",
    index: number
  ) => {
    setSaving(true);
    setNotice(null);
    try {
      await api.deleteMemoryEntry(source, index);
      setNotice({ kind: "ok", text: "Entrada eliminada de la memoria." });
      await loadAll();
      onDataChanged();
    } catch (err) {
      setNotice({
        kind: "err",
        text: err instanceof Error ? err.message : "No se pudo eliminar la entrada.",
      });
    } finally {
      setSaving(false);
    }
  };

  const memoryFileData =
    activeDocId === "user_memory"
      ? vault?.memories.user_memory
      : activeDocId === "agent_memory"
      ? vault?.memories.agent_memory
      : null;

  return (
    <div className="workspace-page obsidian-page">
      <header className="page-header compact">
        <div>
          <span className="page-eyebrow">Memoria Enlazada · Estilo Obsidian</span>
          <h1>Grafo de Conocimiento y Bóveda</h1>
        </div>
        <div className="header-switch-row">
          <div className="segmented-control">
            <button
              type="button"
              className={subMode === "graph" ? "active" : ""}
              onClick={() => setSubMode("graph")}
            >
              <Network size={15} />
              <span>Grafo ({graph?.stats.total_nodes ?? 0})</span>
            </button>
            <button
              type="button"
              className={subMode === "vault" ? "active" : ""}
              onClick={() => setSubMode("vault")}
            >
              <FileText size={15} />
              <span>Bóveda y Memoria</span>
            </button>
          </div>
          <button
            type="button"
            className="btn-outline"
            onClick={() => void loadAll()}
            disabled={loading}
          >
            <RefreshCw size={14} className={loading ? "spin" : ""} />
            <span>Actualizar</span>
          </button>
        </div>
      </header>

      {subMode === "graph" ? (
        <div className="graph-workspace">
          <div className="graph-stage">
            <div className="graph-toolbar">
              <div className="graph-search">
                <Search size={14} />
                <input
                  type="text"
                  placeholder="Filtrar nodos o recuerdos…"
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                />
              </div>
              <div className="graph-zoom-controls">
                <button
                  type="button"
                  title="Acercar"
                  onClick={() => {
                    const nz = Math.min(2.6, transformRef.current.zoom * 1.15);
                    transformRef.current.zoom = nz;
                    setZoom(nz);
                  }}
                >
                  <ZoomIn size={14} />
                </button>
                <span>{Math.round(zoom * 100)}%</span>
                <button
                  type="button"
                  title="Alejar"
                  onClick={() => {
                    const nz = Math.max(0.45, transformRef.current.zoom * 0.87);
                    transformRef.current.zoom = nz;
                    setZoom(nz);
                  }}
                >
                  <ZoomOut size={14} />
                </button>
                <button type="button" title="Centrar grafo" onClick={resetCamera}>
                  <RotateCcw size={14} />
                </button>
              </div>
            </div>

            <div className="graph-legend">
              {(Object.keys(GROUP_META) as GraphNodeGroup[]).map((g) => {
                const meta = GROUP_META[g];
                const hidden = hiddenGroups.has(g);
                return (
                  <button
                    key={g}
                    type="button"
                    className={`legend-chip ${hidden ? "muted" : ""}`}
                    onClick={() => toggleGroup(g)}
                  >
                    <span className="legend-dot" style={{ background: meta.color }} />
                    <span>{meta.label}</span>
                  </button>
                );
              })}
            </div>

            <canvas
              ref={canvasRef}
              className="obsidian-canvas"
              onPointerDown={handlePointerDown}
              onPointerMove={handlePointerMove}
              onPointerUp={handlePointerUp}
              onPointerLeave={() => {
                dragRef.current.type = null;
                setHoveredNodeId(null);
              }}
              onWheel={handleWheel}
            />
          </div>

          <aside className="graph-inspector">
            {selectedNode ? (
              <>
                <div className="inspector-head">
                  <span
                    className="inspector-badge"
                    style={{
                      borderColor: GROUP_META[selectedNode.group]?.color,
                      color: GROUP_META[selectedNode.group]?.color,
                    }}
                  >
                    {GROUP_META[selectedNode.group]?.label}
                  </span>
                  <h2>{selectedNode.label}</h2>
                  {selectedNode.subtitle && (
                    <span className="inspector-sub">{selectedNode.subtitle}</span>
                  )}
                </div>

                <div className="inspector-summary">
                  {selectedNode.summary.split("\n").map((line, i) => (
                    <p key={i}>{line}</p>
                  ))}
                </div>

                {selectedNode.doc_id && (
                  <button
                    type="button"
                    className="btn-primary-solid"
                    onClick={() => {
                      setActiveDocId(selectedNode.doc_id!);
                      setSubMode("vault");
                    }}
                  >
                    <BookOpen size={15} />
                    <span>Abrir nota en Bóveda</span>
                    <ArrowUpRight size={14} />
                  </button>
                )}

                <div className="inspector-links">
                  <h3>Conexiones ({selectedLinks.length})</h3>
                  {selectedLinks.length === 0 ? (
                    <p className="muted-note">Sin enlaces visibles.</p>
                  ) : (
                    <div className="backlinks-list">
                      {selectedLinks.map(({ node, relation }, i) => (
                        <button
                          key={`${node.id}_${i}`}
                          type="button"
                          className="backlink-chip"
                          onClick={() => setSelectedNodeId(node.id)}
                        >
                          <span
                            className="legend-dot"
                            style={{ background: GROUP_META[node.group]?.color }}
                          />
                          <div>
                            <strong>{node.label}</strong>
                            <small>{relation}</small>
                          </div>
                        </button>
                      ))}
                    </div>
                  )}
                </div>
              </>
            ) : (
              <div className="muted-note">
                Haz clic en cualquier nodo del grafo para inspeccionar su contenido y
                conexiones.
              </div>
            )}
          </aside>
        </div>
      ) : (
        <div className="vault-workspace">
          <aside className="vault-tree">
            {["Hermes Memory", "STUDENT_STATE", "KNOWLEDGE"].map((grp) => {
              const items = (vault?.documents ?? []).filter((d) => d.group === grp);
              if (items.length === 0) return null;
              return (
                <div key={grp} className="vault-group">
                  <div className="vault-group-title">{grp}</div>
                  {items.map((doc) => (
                    <button
                      key={doc.id}
                      type="button"
                      className={`vault-file-btn ${activeDoc?.id === doc.id ? "active" : ""}`}
                      onClick={() => setActiveDocId(doc.id)}
                    >
                      {doc.group === "Hermes Memory" ? (
                        <Brain size={14} />
                      ) : (
                        <FileText size={14} />
                      )}
                      <span>{doc.title}</span>
                    </button>
                  ))}
                </div>
              );
            })}
          </aside>

          <section className="vault-editor-pane">
            {activeDoc && (
              <>
                <div className="vault-pane-head">
                  <div>
                    <h2>{activeDoc.title}</h2>
                    <p>{activeDoc.description}</p>
                  </div>
                  <div className="vault-pane-controls">
                    {activeDoc.char_limit !== null && (
                      <span
                        className={`char-budget ${
                          (editorMode === "edit" ? draftContent.length : activeDoc.chars_used) >
                          activeDoc.char_limit
                            ? "over"
                            : ""
                        }`}
                      >
                        {editorMode === "edit" ? draftContent.length : activeDoc.chars_used} /{" "}
                        {activeDoc.char_limit} chars
                      </span>
                    )}
                    <div className="segmented-control">
                      {memoryFileData && (
                        <button
                          type="button"
                          className={editorMode === "cards" ? "active" : ""}
                          onClick={() => setEditorMode("cards")}
                        >
                          <Brain size={14} />
                          <span>Bloques §</span>
                        </button>
                      )}
                      <button
                        type="button"
                        className={editorMode === "preview" ? "active" : ""}
                        onClick={() => setEditorMode("preview")}
                      >
                        <Eye size={14} />
                        <span>Lectura</span>
                      </button>
                      {activeDoc.editable && (
                        <button
                          type="button"
                          className={editorMode === "edit" ? "active" : ""}
                          onClick={() => setEditorMode("edit")}
                        >
                          <Edit3 size={14} />
                          <span>Editar Markdown</span>
                        </button>
                      )}
                    </div>
                  </div>
                </div>

                {notice && (
                  <div className={`feedback-bar feedback-${notice.kind === "ok" ? "ok" : "err"}`}>
                    {notice.kind === "ok" && <Check size={15} />}
                    <span>{notice.text}</span>
                  </div>
                )}

                {editorMode === "cards" && memoryFileData ? (
                  <div className="memory-cards-view">
                    <div className="memory-add-row">
                      <input
                        type="text"
                        placeholder="Añadir recuerdo concreto (ej. Prefiero pistas antes de ver la fórmula completa)"
                        value={newEntryText}
                        onChange={(e) => setNewEntryText(e.target.value)}
                        onKeyDown={(e) => {
                          if (e.key === "Enter") void handleAddMemoryEntry();
                        }}
                      />
                      <button
                        type="button"
                        className="btn-primary-solid"
                        disabled={saving || !newEntryText.trim()}
                        onClick={() => void handleAddMemoryEntry()}
                      >
                        <Plus size={15} />
                        <span>Guardar recuerdo</span>
                      </button>
                    </div>

                    <div className="memory-entries-list">
                      {memoryFileData.entries.map((entry) => (
                        <div key={entry.id} className="memory-block-card">
                          <div className="memory-block-meta">
                            <span>Entrada § {entry.index + 1}</span>
                            <span>{entry.chars} chars</span>
                            <button
                              type="button"
                              className="delete-inline-btn"
                              disabled={saving}
                              onClick={() =>
                                void handleDeleteMemoryEntry(entry.source, entry.index)
                              }
                              title="Olvidar este recuerdo"
                            >
                              <Trash2 size={14} />
                              <span>Olvidar</span>
                            </button>
                          </div>
                          <p>{entry.text}</p>
                        </div>
                      ))}
                    </div>
                  </div>
                ) : editorMode === "edit" && activeDoc.editable ? (
                  <div className="markdown-editor-wrap">
                    <textarea
                      className="markdown-textarea"
                      value={draftContent}
                      onChange={(e) => setDraftContent(e.target.value)}
                    />
                    <div className="editor-footer">
                      <code className="muted-note">{activeDoc.path}</code>
                      <button
                        type="button"
                        className="btn-primary-solid"
                        disabled={saving}
                        onClick={() => void handleSaveDoc()}
                      >
                        <Save size={15} />
                        <span>{saving ? "Guardando…" : "Guardar cambios"}</span>
                      </button>
                    </div>
                  </div>
                ) : (
                  <div className="vault-preview-scroll">
                    <MarkdownMessage content={activeDoc.content || "*Nota vacía.*"} />
                  </div>
                )}
              </>
            )}
          </section>
        </div>
      )}
    </div>
  );
}
