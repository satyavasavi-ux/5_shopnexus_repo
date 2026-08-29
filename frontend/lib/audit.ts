export interface AuditItem {
  id: number;
  name: string;
  status: string;
  domain: string;
  created_at?: string;
}

export async function fetchAuditItems(page = 1, pageSize = 20): Promise<{ items: AuditItem[]; total: number }> {
  const res = await fetch(`/api/v1/audit?page=${page}&page_size=${pageSize}`);
  if (!res.ok) throw new Error("Failed to fetch audit items");
  return res.json();
}

export async function createAuditItem(payload: Partial<AuditItem>): Promise<AuditItem> {
  const res = await fetch(`/api/v1/audit`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error("Failed to create audit item");
  return res.json();
}
