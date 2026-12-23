import { useState, useEffect, lazy, Suspense } from "react";
import { createRoot } from "react-dom/client";
import {
  ShieldCheck,
  ScanLine,
  History,
  ChartNoAxesColumn,
  BookOpen,
  CircleHelp,
  MessageSquareText,
  ImageUp,
  LockKeyhole,
  Gift,
  Landmark,
  ArrowLeftRight,
  ArrowUpRight,
  Trash2,
  Menu,
  X,
  ArrowLeft,
  LoaderCircle,
  Check,
  ClipboardPaste,
  Lightbulb,
} from "lucide-react";
import "@fontsource-variable/inter";
import "./style.css";
import { api, redact, validate, type Result } from "./lib";
const Stats = lazy(() => import("./Stats"));
const nav = [
  ["check", "Scam checker", ScanLine],
  ["history", "History", History],
  ["analytics", "Analytics", ChartNoAxesColumn],
  ["learn", "Awareness centre", BookOpen],
] as const;
const samples = [
  [
    "Fake prize",
    Gift,
    "Congratulations! You have won K10,000 in our MoMo draw. Pay a K150 processing fee now to claim your prize.",
  ],
  [
    "Account alert",
    Landmark,
    "Your mobile money account will be suspended today. Verify your details now at https://example.invalid/verify",
  ],
  [
    "Wrong transfer",
    ArrowLeftRight,
    "Hello, I sent K750 to you by mistake. Please send the money back to a different number immediately.",
  ],
] as const;
const topics = {
  learn: [
    "Awareness centre",
    [
      "Check a reversal before sending money",
      "A fake transfer alert can look like a receipt. Check your balance and transaction history in the official app. Ask the provider to handle a reversal.",
    ],
    [
      "Spot social engineering",
      "A message from a new number may pose as a relative in trouble. Call the number you already know, even if they ask you to keep it secret.",
    ],
    [
      "Avoid phishing",
      "A link may copy your bank’s login screen. Open the app yourself. Never give a caller your PIN, password or one-time code.",
    ],
    [
      "Question prizes and jobs",
      "A payment to unlock a prize or secure an interview is a warning sign. Verify the offer with the organisation independently.",
    ],
    [
      "Report suspected fraud",
      "Stop responding. Contact your provider through its official app or branch promptly, especially if you sent money. Keep evidence private. Use the ZICTA complaints page for communications complaints.",
    ],
  ],
  about: [
    "How it works",
    [
      "1. Review your message",
      "Paste text or extract English text from a screenshot in this browser. Remove personal details before submitting.",
    ],
    [
      "2. Check for warning signs",
      "A logistic regression model compares words and character fragments with labelled examples. Separate safety checks look for requests for codes, fees and other warning signs.",
    ],
    [
      "3. Verify independently",
      "Read the assessment and contact the organisation through a channel you already trust. We cannot verify a sender or transaction.",
    ],
    [
      "About the AI model",
      "The SMS-2 classifier detected 86 of 93 spam texts in a UCI test split but only 4 of 8 fictional local scams. The local cases informed development. These results do not measure real-world fraud detection in Zambia.",
    ],
  ],
  privacy: [
    "Privacy & limitations",
    [
      "What gets processed",
      "Only submit text after removing names, PINs, passwords and codes. Images stay on this device. Text is processed by the app server in memory. The classifier masks digits, common links and email addresses.",
    ],
    [
      "What gets saved",
      "Saving or rating a result stores a summary, date and feedback under a random browser cookie, not your message. Delete it in History before clearing cookies. People sharing this browser can see saved summaries.",
    ],
    [
      "What this cannot do",
      "SafePay AI is independent and not affiliated with a bank, operator or regulator. English only. Short, unfamiliar or mixed-language messages may be misclassified. No assessment confirms safety or blocks payments.",
    ],
  ],
} as const;
function App() {
  const [page, route] = useState(location.hash.slice(1) || "check"),
    [menu, toggle] = useState(false),
    [text, set] = useState(""),
    [busy, wait] = useState(""),
    [error, fail] = useState(""),
    [result, show] = useState<Result | null>(null),
    [rows, list] = useState<Result[]>([]);
  useEffect(() => {
    function change() {
      route(location.hash.slice(1) || "check");
      toggle(false);
      fail("");
      scrollTo(0, 0);
    }
    addEventListener("hashchange", change);
    return () => removeEventListener("hashchange", change);
  }, []);
  const [submitted, snapshot] = useState("");
  const records = page === "analytics" || page === "history";
  useEffect(() => {
    if (records) {
      let alive = true;
      list([]);
      api("history")
        .then((r) => {
          if (alive) list(r);
        })
        .catch(() => {
          if (alive) fail("Could not load saved results.");
        });
      return () => {
        alive = false;
      };
    }
  }, [page]);
  async function run(label: string, fn: () => Promise<void>) {
    wait(label);
    fail("");
    try {
      await fn();
    } catch (e) {
      fail(
        e instanceof TypeError
          ? "Could not connect. Check the server and try again."
          : (e as Error).message,
      );
    } finally {
      wait("");
    }
  }
  const screenshot = page === "screenshot";
  const info =
    page === "learn" || page === "about" || page === "privacy"
      ? topics[page]
      : null;
  function save(feedback?: string) {
    return run("Saving…", async () => {
      if (!result) return;
      const row = result.id
        ? result
        : await api("analyse", "POST", { text: submitted, save: true });
      show({ ...result, id: row.id });
      if (feedback) {
        await api("history/" + row.id, "PATCH", { feedback });
        show({ ...result, id: row.id, feedback });
      }
    });
  }
  return (
    <>
      <header>
        <div className="wrap flex items-center justify-between">
          <a href="#check" className="brand">
            <ShieldCheck />
            SafePay<span>AI</span>
          </a>
          <nav className={menu ? "open" : ""}>
            {nav.map(([key, label, Icon]) => (
              <a
                key={key}
                className={
                  page === key ||
                  (key === "check" && ["screenshot", "result"].includes(page))
                    ? "active"
                    : ""
                }
                href={"#" + key}
                onClick={() => toggle(false)}
              >
                <Icon />
                {label}
              </a>
            ))}
          </nav>
          <a href="#about" className="help" aria-label="How it works">
            <CircleHelp />
            How it works
          </a>
          <button
            aria-label="Menu"
            className="mobile"
            onClick={() => toggle(!menu)}
          >
            {menu ? <X /> : <Menu />}
          </button>
        </div>
      </header>
      <main className="wrap">
        {info ? (
          <article className="panel">
            <h1>{info[0]}</h1>
            {info.slice(1).map(([title, body]) => (
              <section key={title}>
                <h3>{title}</h3>
                <p>{body}</p>
              </section>
            ))}
            {page === "learn" && (
              <div className="links">
                <a href="https://www.zicta.zm/cyber-complaints">
                  ZICTA complaints ↗
                </a>
                <a href="https://www.ncsc.gov.uk/collection/phishing-scams/spot-scams">
                  NCSC scam guidance ↗
                </a>
              </div>
            )}
          </article>
        ) : records ? (
          <article className="panel">
            <h1>{page === "history" ? "Analysis history" : "Analytics"}</h1>
            <p>
              Saved results from this browser only. Not national fraud
              statistics.
            </p>
            {!rows.length ? (
              <section>
                <h3>No saved results yet</h3>
                <a href="#check">Check a message →</a>
              </section>
            ) : page === "analytics" ? (
              <Suspense fallback="Loading charts…">
                <Stats rows={rows} />
              </Suspense>
            ) : (
              rows.map((r) => (
                <section key={r.id}>
                  <button
                    className="float-right"
                    aria-label="Delete saved result"
                    onClick={() =>
                      run("Deleting…", async () => {
                        await api("history/" + r.id, "DELETE");
                        list(rows.filter((x) => x.id !== r.id));
                      })
                    }
                  >
                    <Trash2 />
                  </button>
                  <small>{new Date(r.date!).toLocaleString()}</small>
                  <h3>
                    {r.category} · {r.risk}
                  </h3>
                  <p>
                    {Object.keys(r.signals).join(" · ") ||
                      "No specific warning signs"}{" "}
                    — {r.feedback || "Not rated"}
                  </p>
                </section>
              ))
            )}
          </article>
        ) : page === "result" && result ? (
          <article className="panel">
            <a href="#check">
              <ArrowLeft />
              Back to checker
            </a>
            <h1 className={"risk " + result.risk.split(" ")[0]}>
              {result.risk}
            </h1>
            <h3>{result.category}</h3>
            <p>
              {result.explanation && <b>Local AI summary · </b>}
              {result.explanation ||
                "This is an estimate, not proof of fraud or safety. Verify independently."}
            </p>
            {result.explanation && (
              <small>
                Advisory only. This cannot verify a transaction or sender.
              </small>
            )}
            <section>
              <h3>Warning signs</h3>
              {Object.entries(result.signals).map(([k, v]) => (
                <p key={k}>
                  <b>{k}.</b> {result.explanation?.includes(v) ? null : v}
                </p>
              ))}
              {!Object.keys(result.signals).length && (
                <p>
                  No clear indicators found. This does not confirm the message
                  is safe.
                </p>
              )}
            </section>
            <section>
              <h3>What to do next</h3>
              {result.guidance?.map((g) => (
                <p key={g.text}>
                  {g.text} <a href={g.url}>{g.source} ↗</a>
                </p>
              )) ?? (
                <p>
                  Verify through your provider’s official app before acting.
                  Never share a PIN or code.
                </p>
              )}
            </section>
            <section className="links">
              <button disabled={!!busy || !!result.id} onClick={() => save()}>
                <Check />
                {result.id ? "Saved" : "Save summary"}
              </button>
              {["Helpful", "Incorrect"].map((v) => (
                <button disabled={!!busy} key={v} onClick={() => save(v)}>
                  {result.feedback === v ? "✓ " : ""}
                  {v}
                </button>
              ))}
            </section>
            <small>
              Rating saves the summary, not the message. Delete it in History.
            </small>
          </article>
        ) : (
          <>
            <div className="hero">
              <div>
                <div className="badge">
                  <ShieldCheck />
                  AI-powered scam detection
                </div>
                <h1>
                  Think Before You <span>Transact.</span>
                </h1>
                <p>
                  Check suspicious messages for mobile money scams, phishing
                  <br className="desktop" /> and fraud before you send money or
                  share details.
                </p>
              </div>
              <img alt="" src="/shield.svg" />
            </div>
            <div className="checker panel">
              <div className="bar">
                <a href="#check" className={!screenshot ? "selected" : ""}>
                  <MessageSquareText />
                  Paste message
                </a>
                <a href="#screenshot" className={screenshot ? "selected" : ""}>
                  <ImageUp />
                  Upload screenshot
                </a>
                <a href="#privacy" className="private">
                  <LockKeyhole />
                  Private by default
                </a>
              </div>
              {screenshot && (
                <label className="upload">
                  <ImageUp />
                  Choose screenshot · PNG or JPEG up to 5 MB
                  <input
                    type="file"
                    accept="image/png,image/jpeg"
                    disabled={!!busy}
                    onChange={(e) => {
                      const f = e.target.files?.[0];
                      e.target.value = "";
                      if (f)
                        run("Reading screenshot…", async () => {
                          set("");
                          const { extract } = await import("./ocr");
                          set(await extract(f));
                        });
                    }}
                  />
                </label>
              )}
              {text && (
                <p className="privacy-note">
                  Remove names, PINs, passwords and one-time codes before
                  analysis.
                </p>
              )}
              <div className="field">
                <textarea
                  aria-label="Message"
                  value={text}
                  disabled={!!busy}
                  onChange={(e) => {
                    set(e.target.value);
                    fail("");
                  }}
                  placeholder={
                    screenshot
                      ? "Review and edit extracted text here before analysis…"
                      : "Paste a suspicious SMS, WhatsApp message or payment request here…"
                  }
                />
                <div className="flex justify-between items-center">
                  {text ? (
                    <button
                      onClick={() => {
                        set("");
                        snapshot("");
                        show(null);
                        fail("");
                      }}
                      disabled={!!busy}
                    >
                      <X />
                      Clear
                    </button>
                  ) : (
                    <button
                      onClick={() =>
                        run("Pasting…", async () => {
                          try {
                            set(await navigator.clipboard.readText());
                          } catch {
                            throw Error(
                              "Clipboard unavailable. Paste directly into the text box.",
                            );
                          }
                        })
                      }
                    >
                      <ClipboardPaste />
                      Paste
                    </button>
                  )}
                  <small>{text.length.toLocaleString("en-US")} / 2,000</small>
                </div>
              </div>
              <button
                className="primary"
                disabled={!!busy}
                onClick={() =>
                  run("Analysing message…", async () => {
                    if (!validate(text))
                      throw Error(
                        "Enter a message with 3–2,000 characters and at least one word.",
                      );
                    const safeText = redact(text);
                    const response = await api("analyse", "POST", {
                      text: safeText,
                    });
                    snapshot(safeText);
                    show(response);
                    location.hash = "result";
                  })
                }
              >
                {busy ? (
                  <>
                    <LoaderCircle className="animate-spin" />
                    {busy}
                  </>
                ) : (
                  <>
                    <ScanLine />
                    Analyse message
                  </>
                )}
              </button>
            </div>
            <div className="sampleTitle">
              <Lightbulb />
              Try an example <small>Fictional messages</small>
            </div>
            <div className="samples">
              {samples.map(([label, Icon, value]) => (
                <button
                  key={label}
                  disabled={!!busy}
                  onClick={() => {
                    set(value);
                    fail("");
                    location.hash = "check";
                    document.querySelector("textarea")?.focus();
                  }}
                >
                  <i>
                    <Icon />
                  </i>
                  {label}
                  <ArrowUpRight />
                </button>
              ))}
            </div>
          </>
        )}
        {error && <div role="alert">{error}</div>}
      </main>
      <footer className="wrap">
        <span>SafePay AI v1.0.0 · Independent educational prototype</span>
        <a href="#about">About the AI</a>
        <a href="#privacy">Privacy & limitations</a>
      </footer>
    </>
  );
}
createRoot(document.getElementById("root")!).render(<App />);
