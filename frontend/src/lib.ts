export type Result = {
  id: string | null;
  date?: string;
  feedback?: string;
  category: string;
  risk: string;
  signals: Record<string, string>;
  guidance?: { text: string; source: string; url: string }[];
  explanation?: string;
};
export async function api(path: string, method = "GET", body?: unknown) {
  const r = await fetch("/api/" + path, {
    method,
    headers: { "Content-Type": "application/json", "X-SafePay": "1" },
    body: JSON.stringify(body),
  });
  if (!r.ok)
    throw Error(
      r.status === 422
        ? "Enter a message with 3–2,000 characters and at least one word."
        : "Request failed. Please try again.",
    );
  return r.json();
}
export function validate(text: string) {
  return text.trim().length >= 3 && text.length <= 2000 && /\p{L}/u.test(text);
}
// Keep numeric context for the classifier without transmitting codes or phone numbers.
export function redact(text: string) {
  return text
    .normalize("NFKC")
    .replace(/\S+@\S+/gu, "emailaddress")
    .replace(/(?:https?:\/\/|www\.)\S+/giu, "weblink")
    .replace(/\p{Nd}/gu, "0");
}
export function counts(items: string[]) {
  const map = new Map<string, number>();
  for (const item of items) map.set(item, (map.get(item) ?? 0) + 1);
  return Array.from(map, ([name, value]) => ({ name, value }));
}
