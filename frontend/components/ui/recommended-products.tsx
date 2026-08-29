"use client";
import React, { useState, useEffect } from "react";

export function RecommendedProducts() {
  const [items, setItems] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    setLoading(true);
    fetch(`/api/v1/recommendations`)
      .then((res) => res.json())
      .then((data) => setItems(data.items || []))
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="p-4 border rounded-xl shadow-sm bg-card">
      <h3 className="text-lg font-semibold capitalize mb-2">recommendations Management</h3>
      {loading ? (
        <p className="text-sm text-muted-foreground">Loading recommendations...</p>
      ) : (
        <div className="space-y-2">
          {items.map((item, idx) => (
            <div key={idx} className="p-2 text-sm bg-muted rounded flex justify-between">
              <span>{item.name}</span>
              <span className="text-xs px-2 py-0.5 rounded bg-primary/10 text-primary">{item.status || "active"}</span>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
