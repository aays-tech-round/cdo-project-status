import React from "react";
import { progressColor } from "../../utils/assessmentHelpers";

/**
 * Inline horizontal progress bar with optional label.
 *
 * Props:
 *   pct        {number}  0-100
 *   showLabel  {boolean} show the % text (default true)
 *   width      {number}  bar track width in px (default 110)
 *   height     {number}  bar height in px (default 6)
 */
const ProgressBar = ({ pct, showLabel = true, width = 110, height = 6 }) => {
  const color = progressColor(pct);

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "3px" }}>
      {showLabel && (
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <span style={{ fontSize: "10px", color: "#999" }}>Yes answers</span>
          <span style={{ fontSize: "10px", fontWeight: "700", color }}>{pct}%</span>
        </div>
      )}
      <div
        style={{
          width,
          background: "#e5e7eb",
          borderRadius: "99px",
          height,
          overflow: "hidden",
        }}
      >
        <div
          style={{
            width: `${pct}%`,
            height: "100%",
            background: color,
            borderRadius: "99px",
            transition: "width 0.35s ease",
          }}
        />
      </div>
    </div>
  );
};

export default ProgressBar;
