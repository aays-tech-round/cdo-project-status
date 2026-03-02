import React from "react";

const STATUS_STYLES = {
  Draft:     { background: "#f3f4f6", color: "#555" },
  Submitted: { background: "#fef3c7", color: "#92400e" },
  Feedback:  { background: "#dbeafe", color: "#1e40af" },
  Reviewed:  { background: "#dcfce7", color: "#166534" },
};


const StatusBadge = ({ status }) => {
  const style = STATUS_STYLES[status] || STATUS_STYLES.Draft;

  return (
    <span
      style={{
        display: "inline-flex",
        alignItems: "center",
        gap: "4px",
        padding: "4px 12px",
        borderRadius: "999px",
        fontSize: "12px",
        fontWeight: "700",
        ...style,
      }}
    >
      ⟳ {status}
    </span>
  );
};

export default StatusBadge;
