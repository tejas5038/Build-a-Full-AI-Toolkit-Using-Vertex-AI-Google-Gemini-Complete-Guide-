// Stable + SAFE UI script (with retry + clearer errors)

function getTextEl() {
  return document.getElementById("inputText")
      || document.querySelector("textarea")
      || document.querySelector("input[type='text']");
}

function getResultEl() {
  return document.getElementById("results")
      || document.getElementById("result")
      || document.getElementById("output")
      || document.querySelector("pre");
}

function render(data) {
  const el = getResultEl();
  const pretty = (typeof data === "string") ? data : JSON.stringify(data, null, 2);
  if (el) el.textContent = pretty;
  else alert(pretty);
}

async function postJSON(url, body) {
  const resp = await fetch(url, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(body)
  });

  const ct = resp.headers.get("content-type") || "";
  if (!ct.includes("application/json")) {
    const raw = await resp.text();
    throw new Error(
      `Backend returned non-JSON (status ${resp.status}) from ${url}.\n` +
      raw.slice(0, 400)
    );
  }

  const data = await resp.json();
  if (!resp.ok) {
    throw new Error(
      (data && (data.message || data.error)) ||
      `Request failed (${resp.status}) at ${url}`
    );
  }
  return data;
}

function loadSample(sampleText) {
  const el = getTextEl();
  if (el) el.value = sampleText || "";
}

// --------------------
// Buttons
// --------------------
async function analyzeText() {
  try {
    const text = (getTextEl()?.value || "").trim();
    if (!text) {
      render("Please enter some text first.");
      return;
    }

    // Try /api/analyze first, fallback to /analyze
    let data;
    try {
      data = await postJSON("/api/analyze", { text });
    } catch (e1) {
      console.warn("api/analyze failed, trying /analyze", e1);
      data = await postJSON("/analyze", { text });
    }

    // analysis is a JSON string -> parse for readability
    if (typeof data.analysis === "string") {
      try {
        const parsed = JSON.parse(data.analysis);
        render({ ...data, analysis: parsed });
        return;
      } catch {}
    }

    render(data);
  } catch (e) {
    console.error(e);
    render("Analyze failed:\n" + (e.message || String(e)));
  }
}

async function getSentiment() {
  try {
    const text = (getTextEl()?.value || "").trim();
    if (!text) {
      render("Please enter some text first.");
      return;
    }

    let data;
    try {
      data = await postJSON("/api/sentiment", { text });
    } catch (e1) {
      console.warn("api/sentiment failed, trying /sentiment", e1);
      data = await postJSON("/sentiment", { text });
    }

    if (data.result) {
      try {
        const parsed = JSON.parse(data.result);
        render(parsed);
      } catch {
        render(data.result);
      }
      return;
    }
    render(data);
  } catch (e) {
    console.error(e);
    render("Sentiment failed:\n" + (e.message || String(e)));
  }
}

async function summarizeText() {
  try {
    const text = (getTextEl()?.value || "").trim();
    if (!text) {
      render("Please enter some text first.");
      return;
    }

    let data;
    try {
      data = await postJSON("/api/summary", { text });
    } catch (e1) {
      console.warn("api/summary failed, trying /summary", e1);
      data = await postJSON("/summary", { text });
    }

    render(data.summary || data);
  } catch (e) {
    console.error(e);
    render("Summary failed:\n" + (e.message || String(e)));
  }
}

async function extractEntities() {
  try {
    const text = (getTextEl()?.value || "").trim();
    if (!text) {
      render("Please enter some text first.");
      return;
    }

    let data;
    try {
      data = await postJSON("/api/entities", { text });
    } catch (e1) {
      console.warn("api/entities failed, trying /entities", e1);
      data = await postJSON("/entities", { text });
    }

    if (data.entities) {
      try {
        const parsed = JSON.parse(data.entities);
        render(parsed);
      } catch {
        render(data.entities);
      }
      return;
    }
    render(data);
  } catch (e) {
    console.error(e);
    render("Entities failed:\n" + (e.message || String(e)));
  }
}

const summarize = summarizeText;
