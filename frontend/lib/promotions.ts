export interface PromotionsItem {
  id: number;
  name: string;
  status: string;
  domain: string;
  created_at?: string;
}

export async function fetchPromotionsItems(page = 1, pageSize = 20): Promise<{ items: PromotionsItem[]; total: number }> {
  const res = await fetch(`/api/v1/promotions?page=${page}&page_size=${pageSize}`);
  if (!res.ok) throw new Error("Failed to fetch promotions items");
  return res.json();
}

export async function createPromotionsItem(payload: Partial<PromotionsItem>): Promise<PromotionsItem> {
  const res = await fetch(`/api/v1/promotions`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error("Failed to create promotions item");
  return res.json();
}
