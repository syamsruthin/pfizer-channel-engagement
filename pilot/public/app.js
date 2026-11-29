// One page, three views. Plain JavaScript, no libraries. Everything shown comes from /api/run.
const $ = (id) => document.getElementById(id);
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const inr = (n) => "INR " + Number(n || 0).toLocaleString("en-IN");
const CNF = { "CF-N01": "Gurugram", "CF-N02": "Lucknow", "CF-E01": "Kolkata", "CF-W01": "Bhiwandi", "CF-S01": "Chennai", "CF-S02": "Hyderabad" };
let emails = [];

for (const [code, city] of Object.entries(CNF)) for (const id of ["scheme-cnf", "stock-cnf"]) $(id).add(new Option(`${code} ${city}`, code));
$("stock-cnf").value = "CF-E01";

document.querySelectorAll("#tabs button").forEach((b) => b.addEventListener("click", () => {
  document.querySelectorAll("#tabs button").forEach((x) => x.classList.toggle("on", x === b));
  for (const v of ["email", "scheme", "stock"]) $("f-" + v).hidden = v !== b.dataset.view;
  $("out").innerHTML = ""; $("status").textContent = "";
}));

fetch("/api/emails").then((r) => r.json()).then((list) => {
  emails = list;
  for (const e of list) $("email").add(new Option(`${e.email_id} · ${e.from_name} · ${e.subject}`, e.email_id));
  showMail();
}).catch(() => { $("status").innerHTML = '<span class="err">Could not load the mailbox. Check /api/health.</span>'; });
const showMail = () => { const e = emails.find((x) => x.email_id === $("email").value); $("email-body").textContent = e ? `Received ${e.received_date} · mailbox code ${e.stockist_code_by_mailbox_rule || "none"}\n\n${e.body}` : ""; };
$("email").addEventListener("change", () => { $("claim").value = ""; showMail(); });

const evidence = (list) => (list || []).map((e) => `<div class="ev">${esc(e.file)} row${e.row_count > 1 ? "s" : ""} ${e.rows.join(", ")}${e.row_count > e.rows.length ? ` … (${e.row_count} rows)` : ""} · ${Object.entries(e.values || {}).map(([k, v]) => `${esc(k)}=${esc(v)}`).join(", ")}</div>`).join("");
const tag = (s) => `<span class="tag ${esc(String(s).split(" ")[0])}">${esc(String(s).replace("_", " "))}</span>`;
const head = (d, rec) => `<div class="card ${esc(String(rec).split(" ")[0])}"><div class="rec">${esc(rec)}</div><div class="owner">Decision owner: ${esc(d.decided_by)}</div><p>${esc(d.note)}</p>
  <div class="ev">Note written by: ${esc(d.note_by)} · ${d.cost.model_calls} model call(s), ${d.cost.tokens} tokens, ${d.cost.seconds}s</div></div>`;

function renderClaim(d) {
  let h = head(d, d.recommendation);
  if (d.source) h += `<div class="ev">Source: ${esc(d.source.file)} ${d.source.email_id ? esc(d.source.email_id) : "row " + d.source.rows} · claim date ${esc(d.claim_date)}</div>`;
  for (const n of d.notes || []) h += `<p class="hint">${esc(n)}</p>`;
  (d.lines || []).forEach((it, i) => {
    const l = it.line;
    h += `<h2>Line ${i + 1}: ${esc(l.sku_code || l.product_text || "product not identified")} · batch ${esc(l.batch_no || "none")} · qty ${esc(l.qty ?? "none")} ${tag(it.recommendation)}</h2>
      <div class="wrap"><table><tr><th>Check</th><th>Result</th><th>What was found</th><th>Rule</th></tr>` +
      it.checks.map((c) => `<tr><td>${esc(c.check)}</td><td>${tag(c.status)}</td><td>${esc(c.message)}${evidence(c.evidence)}</td><td>${esc(c.clause)}</td></tr>`).join("") + "</table></div>";
  });
  return h;
}

function renderScheme(d) {
  const s = d.summary;
  const short = d.rows.some((r) => r.recommendation === "LEAVE OUT" && r.first_batch); // left out for shelf life, with stock
  let h = head(d, `${s.leave_out} of ${s.pairs} product and C&F pairs: LEAVE OUT`) +
    `<div class="kpis"><div><b>${inr(s.expected_return_inr)}</b>expected back across every pair with stock${short ? ", including those to leave out for short shelf life" : ""}</div><div><b>${inr(s.extra_from_scheme_inr)}</b>of that, above the off-scheme rate (an association; on the low side)</div>
     <div><b>${s.free_goods_pct}%</b>free goods last quarter (cap ${s.cap_pct}%, CO-POL-014 §4.4)</div></div>
     <h2>Not checked by this tool</h2>` + (d.not_checked || []).map((n) => `<p class="hint">${esc(n.test)} ${esc(n.why)} (${esc(n.clause)})</p>`).join("") +
    `<h2>By product and C&amp;F, as of ${esc(d.as_of)}</h2><div class="wrap"><table><tr><th>C&amp;F</th><th>Product</th><th>Recommendation</th><th>Why</th><th>Rule</th></tr>` +
    d.rows.map((r) => `<tr><td>${esc(r.cnf_code)}</td><td>${esc(r.sku_code)} ${esc(r.product)} (Tier ${r.tier})</td><td>${tag(r.recommendation)}</td><td>${esc(r.reason)}${evidence(r.evidence)}</td><td>${esc(r.clause)}</td></tr>`).join("") + "</table></div>" +
    `<h2>Return rates used</h2><p class="ev">${esc(d.rate_source)}</p><div class="wrap"><table><tr><th>Months of shelf life left at invoice</th><th>On scheme</th><th>Came back</th><th>Invoice lines</th></tr>` +
    d.rate_table.map((r) => `<tr><td>${esc(r.months_left)}</td><td>${r.on_scheme ? "yes" : "no"}</td><td>${r.return_pct}%</td><td>${r.invoice_lines.toLocaleString("en-IN")}</td></tr>`).join("") + "</table></div>" +
    `<p class="ev">${esc(d.rate_method)}</p>` +
    `<p class="ev">The pilot uses these rates only for the expected-back figures, which are therefore on the low side; no leave-out depends on them.</p>`;
  return h;
}

function renderStock(d) {
  if (!d.found) return `<div class="card NOT"><div class="rec">NOT FOUND</div><p>${esc(d.message)}</p></div>`;
  const s = d.summary;
  let h = head(d, `${d.cnf_code} ${d.city}: ${s.frozen_lots} lots not moving, ${s.skus_at_zero} of ${s.skus_total} products at zero`) +
    `<div class="kpis"><div><b>${inr(s.stock_value_inr)}</b>stock at PTS</div><div><b>${s.months_of_cover}</b>months of cover</div><div><b>${inr(s.frozen_value_inr)}</b>in lots not moving</div></div>`;
  h += `<h2>Lots not moving (soonest last pick day first)</h2>` + (d.frozen_lots.length ? `<div class="wrap"><table><tr><th>Product</th><th>Batch</th><th>Packs</th><th>Last pick day</th><th>Action</th><th>Why</th><th>Rule</th></tr>` +
    d.frozen_lots.map((r) => `<tr><td>${esc(r.sku_code)} ${esc(r.product)}</td><td>${esc(r.batch_no)}</td><td>${r.packs.toLocaleString("en-IN")}<div class="ev">${inr(r.value_inr)}</div></td><td>${esc(r.last_pick_day)}<div class="ev">${esc(r.last_pick_clause)}</div></td><td>${tag(r.recommendation)}</td><td>${esc(r.reason)}${evidence(r.evidence)}</td><td>${esc(r.clause)}</td></tr>`).join("") + "</table></div>" : `<p class="hint">None found. Every lot changed quantity in the last two months.</p>`);
  h += `<h2>Products at zero stock</h2>` + (d.zero_stock.length ? `<div class="wrap"><table><tr><th>Product</th><th>Action</th><th>Why</th><th>Rule</th></tr>` +
    d.zero_stock.map((r) => `<tr><td>${esc(r.sku_code)} ${esc(r.product)}</td><td>${tag(r.recommendation)}</td><td>${esc(r.reason)}${evidence(r.evidence)}</td><td>${esc(r.clause)}</td></tr>`).join("") + "</table></div>" : `<p class="hint">None.</p>`);
  return h;
}

async function go(body, render) {
  $("out").innerHTML = ""; $("status").textContent = "Working… reading the data and checking the rules.";
  try {
    const res = await fetch("/api/run", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
    const d = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(d.error || `Server returned ${res.status}`);
    $("out").innerHTML = render(d); $("status").textContent = "";
  } catch (err) { $("status").innerHTML = `<span class="err">Error: ${esc(err.message)}. Nothing was decided. Check /api/health.</span>`; }
}
$("f-email").addEventListener("submit", (e) => { e.preventDefault(); const c = $("claim").value.trim(); go(c ? { view: "claim", claim_no: c } : { view: "email", email_id: $("email").value }, renderClaim); });
$("f-scheme").addEventListener("submit", (e) => { e.preventDefault(); go({ view: "scheme", cnf_code: $("scheme-cnf").value }, renderScheme); });
$("f-stock").addEventListener("submit", (e) => { e.preventDefault(); go({ view: "stock", cnf_code: $("stock-cnf").value }, renderStock); });
