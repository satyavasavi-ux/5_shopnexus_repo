export interface NotificationsItem {
  id: number;
  name: string;
  status: string;
  domain: string;
  created_at?: string;
}

export async function fetchNotificationsItems(page = 1, pageSize = 20): Promise<{ items: NotificationsItem[]; total: number }> {
  const res = await fetch(`/api/v1/notifications?page=${page}&page_size=${pageSize}`);
  if (!res.ok) throw new Error("Failed to fetch notifications items");
  return res.json();
}

export async function createNotificationsItem(payload: Partial<NotificationsItem>): Promise<NotificationsItem> {
  const res = await fetch(`/api/v1/notifications`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error("Failed to create notifications item");
  return res.json();
}
