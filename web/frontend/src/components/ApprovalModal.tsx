import { ShieldAlert } from "lucide-react";
import type { PendingApproval } from "../types/api";

interface ApprovalModalProps {
  approval: PendingApproval | null;
  isSubmitting: boolean;
  onDecide: (choice: "once" | "session" | "deny") => void;
}

export function ApprovalModal({
  approval,
  isSubmitting,
  onDecide,
}: ApprovalModalProps) {
  if (!approval) return null;

  return (
    <div className="drawer-overlay">
      <div className="approval-modal" role="dialog" aria-modal="true">
        <div className="approval-header">
          <ShieldAlert size={22} />
          <h3>Confirmación de ejecución requerida</h3>
        </div>
        <p className="approval-desc">
          {approval.reason ||
            "SAIA-HERMES solicita tu autorización antes de ejecutar el siguiente comando en el entorno local:"}
        </p>
        {approval.command && (
          <pre className="approval-cmd">
            <code>{approval.command}</code>
          </pre>
        )}
        <div className="approval-actions">
          <button
            type="button"
            className="btn-secondary"
            disabled={isSubmitting}
            onClick={() => onDecide("deny")}
          >
            Denegar
          </button>
          <button
            type="button"
            className="btn-secondary"
            disabled={isSubmitting}
            onClick={() => onDecide("session")}
          >
            Permitir en esta sesión
          </button>
          <button
            type="button"
            className="btn-primary"
            disabled={isSubmitting}
            onClick={() => onDecide("once")}
          >
            Permitir una vez
          </button>
        </div>
      </div>
    </div>
  );
}
