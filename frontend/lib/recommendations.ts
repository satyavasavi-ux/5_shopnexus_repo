export interface RecommendationsItem {
  id: number;
  name: string;
  status: string;
  domain: string;
  created_at?: string;
}

export async function fetchRecommendationsItems(page = 1, pageSize = 20): Promise<{ items: RecommendationsItem[]; total: number }> {
  const res = await fetch(`/api/v1/recommendations?page=${page}&page_size=${pageSize}`);
  if (!res.ok) throw new Error("Failed to fetch recommendations items");
  return res.json();
}

export async function createRecommendationsItem(payload: Partial<RecommendationsItem>): Promise<RecommendationsItem> {
  const res = await fetch(`/api/v1/recommendations`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error("Failed to create recommendations item");
  return res.json();
}
