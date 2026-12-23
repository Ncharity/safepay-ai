import {
  BarChart,
  Bar,
  Tooltip,
  XAxis,
  YAxis,
  ResponsiveContainer,
} from "recharts";
import { counts, type Result } from "./lib";
export default function Stats({ rows }: { rows: Result[] }) {
  const series: Record<string, string[]> = {
    "Risk distribution": rows.map((r) => r.risk),
    "Predicted categories": rows.map((r) => r.category),
    "Warning signs": rows.flatMap((r) => Object.keys(r.signals)),
    "Analyses by day (UTC)": rows.map((r) => r.date!.slice(0, 10)).sort(),
    Feedback: rows.map((r) => r.feedback || "Not rated"),
  };
  return (
    <>
      <h3>{rows.length} saved {rows.length === 1 ? "analysis" : "analyses"}</h3>
      {Object.entries(series).map(([title, values]) => {
        const data = counts(values);
        return (
          <section key={title}>
            <h3>{title}</h3>
            {!data.length ? (
              "No warning signs"
            ) : (
              <ResponsiveContainer width="100%" height={data.length * 46 + 50}>
                <BarChart layout="vertical" data={data}>
                  <XAxis type="number" allowDecimals={false} />
                  <YAxis
                    width={135}
                    dataKey="name"
                    type="category"
                    tick={{ fontSize: 12 }}
                  />
                  <Tooltip />
                  <Bar dataKey="value" fill="#0d9488" radius={5} barSize={20} />
                </BarChart>
              </ResponsiveContainer>
            )}
          </section>
        );
      })}
    </>
  );
}
