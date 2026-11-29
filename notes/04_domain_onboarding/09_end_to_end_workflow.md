# 09 — End-to-end business workflow: how it all connects

Labels and source keys: see [README](README.md).

This file follows one strip of medicine and its money from the factory to the incinerator, marks where each
problem (S1–S12, file 08) enters, and names who owns each step.

---

## 1. The whole loop on one page

```
 PLAN                    MOVE                       SELL                        LIVE IN THE TRADE         COME BACK                    SETTLE / DESTROY
 ────                    ────                       ────                        ─────────────────         ─────────                    ────────────────
 [1] National forecast   [3] Monthly STN            [5] Stockist orders         [8] Stockist sells to     [10] Near expiry / expired   [13] Finance raises CN
     (Demand Planning)       CDC → 6 C&Fs                via MR / direct              chemists (secondary,      → stockist sends claim       (≤30 days policy;
          │                  2 months cover,             │                            invisible)                + goods to C&F               ~45 actual)
 [2] Split by FY25             ≤1.2 per shipment     [6] C&F picks batch        [9] Unsold stock ages      [11] C&F logs, checks,        [14] CN adjusted against
     allocation shares    [4] C&F receives,             (FEFO rule)                 (scheme stock,            searches register,            stockist balance
     (stale) ─── S2           stores by batch       [7] Pfizer invoice =            sub-stockists) ── S1,S8   verifies in 10 days           (late CN → payment
                              (WMS) ── S3               PRIMARY sale                                          ── S4, S5, S12                hold ── S7)
                                                        - short → cancel ── S2                               [12] Sends to Finance        [15] Monthly witnessed
                                                        - scheme 22nd–end ── S1                                                            destruction; C&F stock
                                                        - RSL <60% ── S6                                                                   <60 days written off ── S3
                                                        - transport ── S9
```

Sources for each step are in the table below.

---

## 2. Step by step

| # | Step | Owner | Rule / document | What goes wrong here | Scenario |
|---|---|---|---|---|---|
| 1 | National SKU × month forecast | Vaishali, Demand Planning | D3 Sch 2 §2.2; D4 §6 | Not the main problem: MAPE ~14% unchanged [VN5]. Scheme overlay arrives as one number per SKU [D4 §6; VN5] | S10 |
| 2 | Split between C&Fs by allocation share | Vaishali; changes via RDM; annual review | D3 Sch 2 §2.2 | Shares still FY25 [D4 §2; VN5]; review "to be confirmed" [D6 §5 A3] | S2 |
| 3 | Monthly stock transfer CDC → C&F | Supply Chain (Kavita) | D3 Sch 2 §2.1–2.2 | Kolkata keeps receiving (41 pallets in July [IB-03]); Lucknow capped | S2 |
| 4 | C&F receives and stores by batch in its WMS | C&F agent | D3 §4, §6.2; Sch 2 §2.1 | Kolkata WMS changed ~Feb 2026 without batch rule [VN6] | S3 |
| 5 | Stockist orders | Stockist; MR / RSM | D2 §3 (credit), §4 (schemes) | Credit block may stop orders [D2 §3.2]; scheme MOQ 1.5× pushes volume [D2 Ann. B] | S1, S7 |
| 6 | C&F picks the batch | C&F agent | D3 §6.3 FEFO; Sch 2 §2.3 | Kolkata picks front rack, not FEFO [VN6; F01 Problem 4] | S3 |
| 7 | Pfizer invoice = primary sale (SAP; IRN; e-way bill) | C&F posts in company SAP | D3 §4.2; D2 §8.1 | Short lines cancelled, no back orders [D3 Sch 2 §2.4]; 30% of FY26 sales in last 9 days [D6 §1.1]; short-dated dispatch [D2 §7.1; IB-01]; transport delays [IB-14] | S1, S2, S6, S9 |
| 8 | Stockist sells to chemists / sub-stockists | Stockist | — (invisible: D1 §3) | Company cannot see stock or sales; §4.5 norm unenforceable [D2 §4.5 note] | S1, S8 |
| 9 | Stock ages in the trade | — | — | Scheme stock not prescribed ("Primary… ahead of… Rx" [D6 §2]); "company takes it back" [VN3; IB-25] | S1, S8 |
| 10 | Stockist raises NE / expired / breakage / short-supply claim | Stockist | D2 §5.1–5.5 | Out-of-window, over-quantity, no invoice, resubmissions | S4, S5, S12 |
| 11 | C&F logs, checks window / invoice / quantity, searches register, verifies physically ≤ 10 working days | C&F agent (₹45 per line) | D2 §5.6; D3 Sch 2 §2.6; D3 §5.1 | Register search skipped [IB-07]; resubmission coached [VN4]; verification on time 82–94% vs 95% [D3 p.4] | S4 |
| 12 | Verified claim to Commercial Finance | C&F agent | D3 Sch 2 §2.6 step 5 | Monthly spreadsheet; duplicates only visible after consolidation [D4 §4] | S4 |
| 13 | Finance approves, raises CN in SAP (IRN, GSTR-1) | Neha's team of two | D2 §5.6–5.7; D1 §5 | No billing-history check [D4 §4]; ~45 days [D6 §1]; 360 pending [IB-21] | S4, S5, S7 |
| 14 | CN adjusted against stockist's balance | Commercial Finance | D2 §3.3 | Late CN → stockist withholds payment [IB-19; VN4; EML-024] | S7 |
| 15 | Monthly witnessed destruction; C&F stock < 60 days written off | C&F + company rep; CFO approves write-offs | D3 Sch 2 §2.7; D2 §7.2; D1 §4 | Kolkata frozen lots will hit the block from 30 Jan 2027 [F01 Problem 4] | S3 |

---

## 3. The two loops that feed each other (INTERP)

**Loop 1 — the scheme loop (S1 → S7 → S4):**
quarterly primary target → quarter-end scheme → stock loaded into the trade → months later it nears expiry →
claims rise → two-person Finance team falls behind → CNs take 45 days → stockists resubmit and hold payments →
duplicates slip through → returns provision rises → pressure on next quarter's numbers → another scheme.
Sources: D6 §4, §1.1, §2; VN3; IB-25; D4 §4; IB-19; IB-06–07; IB-21.

**Loop 2 — the allocation loop (S2 ↔ S3 ↔ S1):**
frozen FY25 shares → Kolkata over-supplied while Bengal demand falls → godown full, old lots at the back (made worse by
the WMS change) → write-offs and short-dated dispatch; meanwhile Lucknow is under-supplied → scheme orders cannot be
filled (national Tier A fill 54% in Sep 2026, by quantity with free packs counted as supplied; 48.0% without; F01 §3 reads it as mainly a scheme-window effect [F01 §3, §7.3]) → fill rate falls → stockists buy competitors' molecules.
Sources: D4 §2, §5; VN5; IB-03, IB-16; VN6; F01 Problems 2, 4.

**Where they meet:** the CFO sees both loops as one symptom — "short and long at the same time" — and reads it as a
forecasting failure [D1 App. A]. Neither loop starts in the forecast.

---

## 4. Where the money leaks, in rupees (DATA, F01 §2, first-pass)

The rows are different kinds of money and must not be added together (decision D210; wording updated 16 Nov 2026).

| Leak point | Step | Size |
|---|---|---|
| Scheme stock returning above the normal rate | 7–10 | ₹3.6 cr / yr, about ₹10 per ₹100 supplied on scheme; an estimate and an association (decision D483, replaces ₹2.1–3.8 cr) (+ ₹6.6 cr / yr free goods at PTS value, decision D230) |
| Orders unsupplied outside scheme windows | 7 | ₹5.15 cr / yr (sales value at PTS, not profit; some re-ordered; an opportunity, not a confirmed loss, decision D211) |
| Short-dated dispatch, extra returns | 7 | ~₹0.3–1.0 cr / yr (directional; overlaps the first row; was ~₹0.6 cr, replaced by D519) |
| Kolkata frozen lots | 6, 15 | ₹59.9 lakh at 31 Aug 2026 (37 lots, ₹48.3 lakh at 30 Sep in the app; replaces "now", D513), an exposure at full PTS (decision D212); first lots' last pick day 30 Jan 2027 (decision D239) |
| Claims credited against policy, clear-cut | 11–13 | ₹22 lakh / yr (was ₹21–23 lakh, replaced by D518) |
| No-invoice claims (needs a person, not leakage) | 11–13 | ₹66 lakh / yr credited |
| Pending CNs (cash) | 13–14 | ₹95.95 lakh |
| Breakage | 7, 10 | ₹8 lakh in 30 months — not pursued |

These rows overlap and must not simply be added (decision log §N open choice 6: show money by kind with one
non-overlapping range — still open).

---

## 5. Where the proposed tool sits in the loop (decisions D35–D37)

| View | Sits at step | Owner who decides | Cadence |
|---|---|---|---|
| Scheme outlook | Before step 5, at circular approval | NSM (CFO for cap exceptions) | Before each quarter-end circular (next: December, SC/26/12 (ASSUME: number inferred from the Annexure B pattern)) |
| Stock at risk | Between steps 3 and 6, and before step 15 | RDM and Head of Supply Chain | Monthly, before replenishment |
| Claim check | Between steps 11 and 13 | Commercial Finance claims executive | Every claim, on arrival |

The tool reads extracts only and writes nothing back; each decision stays with its owner [D1 §6].
