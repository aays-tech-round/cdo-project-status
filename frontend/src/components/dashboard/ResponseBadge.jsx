import React from "react";

const ResponseBadge = ({ value }) => {
  if (!value) return <span style={{ color: "#aaa", fontSize: "12px" }}>—</span>;

  const map = {
    yes:     { bg: "#dcfce7", color: "#15803d", label: "Yes" },
    no:      { bg: "#fee2e2", color: "#b91c1c", label: "No" },
    partial: { bg: "#fef3c7", color: "#92400e", label: "Partial" },
  };

  const s = map[value.toLowerCase()] || { bg: "#f3f4f6", color: "#555", label: value };

  return (
    <span style={{ padding: "2px 10px", borderRadius: "20px", fontSize: "11px", fontWeight: "600", background: s.bg, color: s.color }}>
      {s.label}
    </span>
  );
};

export default ResponseBadge;