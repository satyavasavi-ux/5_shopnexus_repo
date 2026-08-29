export interface ShippingItem {
  id: number;
  name: string;
  status: string;
  domain: string;
  created_at?: string;
}

export async function fetchShippingItems(page = 1, pageSize = 20): Promise<{ items: ShippingItem[]; total: number }> {
  const res = await fetch(`/api/v1/shipping?page=${page}&page_size=${pageSize}`);
  if (!res.ok) throw new Error("Failed to fetch shipping items");
  return res.json();
}

export async function createShippingItem(payload: Partial<ShippingItem>): Promise<ShippingItem> {
  const res = await fetch(`/api/v1/shipping`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error("Failed to create shipping item");
  return res.json();
}
