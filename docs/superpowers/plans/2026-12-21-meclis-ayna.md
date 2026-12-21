# Meclis ve Ayna Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a law-building parliament phase every even turn, five social groups, a culture power, per-turn law effects and an end-of-run "Ayna" (mirror) to the existing game without breaking the 3D scene or determinism.

**Architecture:** All rules live in the `Sim` IIFE in `index.html` (pure, seeded by `G.rng`); new content (law parts, precedents, name tables) lives in `content/laws.js` and `content/precedents.js`, inlined by `tools/build_content.py`. The UI adds `meclisPhase()` to `runTurn()` between `eventPhase` and `budgetPhase`, and an Ayna block at the top of `endGame()`. Player law decisions are recorded in `REC.l` and replayed by `Sim.replay`.

**Tech Stack:** Vanilla JS in one HTML file, Three.js r128, Playwright (pre-installed) for headless tests, Node ≥18.

**Spec:** `docs/superpowers/specs/2026-12-21-meclis-ayna-design.md`

## Global Constraints

- Single file `index.html`; content in `content/*.js` between `/*@content:<name>*/ … /*@end*/`, rebuilt with `python3 tools/build_content.py`.
- Simulation deterministic: only `G.rng` for randomness; same seed + same `TURNS` ⇒ identical state. `RUN_KEY` goes from `baskan-sensin-run-v9` to `baskan-sensin-run-v10`.
- Groups (keys / labels): `isci` İşçiler, `sirket` Şirketler, `ciftci` Çiftçiler, `ogrenci` Öğrenciler, `emekli` Emekliler.
- Meclis on every even turn (t = 2, 4, 6 …), before budget; on election turns it still comes before the election.
- Max 4 laws in force; a full parliament requires repealing one to propose a new one.
- Per-turn effect of one law capped at ±1 cash, ±2 per power, ±3 per group.
- Ayna axes: Sert, Yumuşak, Kültür, Akademi, Bilgi, Ekonomi, each 0–100.
- No real politician, party or symbol; nothing derogatory toward Turkey; satirical tone, no sermons.
- Mobile: no horizontal overflow at 390 px and 400 px; Meclis interaction target 20–40 s.
- Balance targets: smart play efsane 32–52%; no Meclis policy beats another by > 10 points on efsane; law pass rate 50–75% per policy; smart-play average end `cult` 35–60.
- Commands run with `NODE_PATH=$(npm root -g)`; tests use `--three <path to three.min.js>` (local copy at `$SP/three/package/build/three.min.js`).
- Do not publish JSON files containing `data:` URIs; textures stay `models/*.jpg`.

## Review Focus

1. Resuming a saved run mid-turn after a Meclis decision: the law must not be applied twice or lost (test in Task 4).
2. Parliament full (4 laws) and the player wants to pass: "Pas geç" must stay possible and costless (test in Task 3).
3. Every part combination yields a grammatical Turkish sentence with no `undefined` (test in Task 1).
4. Run ends (iflas/darbe) on the turn a law passes: Ayna still renders with that law (test in Task 6).
5. A run with zero laws: Ayna shows a fallback name and no empty precedent block (test in Task 5).

---

### Task 1: Law content and shared test harness

**Files:**
- Create: `content/laws.js`, `content/precedents.js`, `tests/lib/game.mjs`, `tests/meclis.mjs`
- Modify: `index.html` (add `/*@content:laws*/` and `/*@content:precedents*/` markers inside `Sim`, before `function create`), `tests/smoke.mjs` (use the shared harness), `tools/validate_content.mjs`

**Interfaces:**
- Produces (inside Sim, exported on the Sim return object):
  - `GROUPS: [{ k, n, seats0 }]` — seats0 = `{isci:28, sirket:18, ciftci:20, ogrenci:14, emekli:20}` (sum 100).
  - `PARTS: [{ id, col: 'kimden'|'kime'|'nasil', l, s, grp: {groupKey: -2..2}, now: fx, turn: fx, d?: {in, fx, msg}, tags: string[] }]` — `l` button label, `s` sentence fragment. 6 parts per column, exactly the lists in the spec's "Yasa parçaları".
  - `lawText(kimdenId, kimeId, nasilId) -> string` — `${kimden.s} bir pay, ${nasil.s} ${kime.s} geçer.` with first letter capitalised.
  - `NAMES: { kime: {tag: noun}, nasil: {tag: suffix}, fallback: 'Kararsız Cumhuriyet' }`.
  - `PRECEDENTS: [{ id, title, works, stumbles, tags: string[] }]` — 12–16 entries, institution/experiment level only.
- Produces (`tests/lib/game.mjs`): `openGame({ three }) -> Promise<{ page, browser, errors: string[] }>` — the page-loading code currently at the top of `tests/smoke.mjs`.

- [ ] **Step 1: Extract the harness.** Move browser launch, route and `page.goto` from `tests/smoke.mjs` into `openGame`; smoke imports it.
- [ ] **Step 2: Run smoke.** `NODE_PATH=$(npm root -g) node tests/smoke.mjs --three $SP/three/package/build/three.min.js` → ends with `errors: none`.
- [ ] **Step 3: Write failing test `tests/meclis.mjs` → "law text".** Evaluates in page: for every (kimden, kime, nasil) of `Sim.PARTS` (216 combos) `Sim.lawText(...)` contains no `undefined`, ends with `geçer.`, starts uppercase; `Sim.PARTS.filter(p=>p.col===c).length === 6` for each column; `Sim.GROUPS` seats sum to 100; every part's `turn` respects the caps (|cash| ≤ 1, each power ≤ 2, each group ≤ 3); `Sim.PRECEDENTS.length` between 12 and 16; tags `piyasa`, `devlet`, `kultur` each appear on at least 3 parts; every `kime`/`nasil` part has exactly one tag present in `NAMES.kime`/`NAMES.nasil` (the `kime` part "Kooperatiflere" carries `koop`, the `nasil` part "Ortak mülk" carries `ortak`); `AXIS_WORDS` covers all 6 axes.
- [ ] **Step 4: Run it** → FAIL (`Sim.PARTS` undefined).
- [ ] **Step 5: Write `content/laws.js` and `content/precedents.js`, add markers, run `python3 tools/build_content.py`, export the names.** Extend `tools/validate_content.mjs` to check the same caps.
- [ ] **Step 6: Run `tests/meclis.mjs`** → `law text: ok`.
- [ ] **Step 7: Commit** `content/laws.js content/precedents.js tests/ index.html tools/validate_content.mjs` — "Meclis: law parts, precedents, shared test harness".

### Task 2: Groups and culture in the simulation

**Files:**
- Modify: `index.html` (`create`, `applyFx`, `beginTurn`, `resolve`)
- Test: `tests/meclis.mjs`

**Interfaces:**
- Consumes: `GROUPS` (Task 1).
- Produces:
  - `G.grp = {isci:55, sirket:55, ciftci:55, ogrenci:55, emekli:55}`, `G.grp0` (copy at start), `G.seats` (copy of seats0), `G.v.cult = 30`.
  - `applyFx` accepts group keys (`isci` … `emekli`) → `G.grp[k]`, clamped 0–100; `cult` already works via `k in G.v`.
  - In `beginTurn` after income: `G.soft += G.v.cult / 40`; `G.grp.ogrenci` and `G.grp.emekli` += `(G.v.cult - 50) / 50`; then `G.appr += (avg(G.grp) - G.appr) * 0.25`.
  - In `resolve` where `G.alloc` is applied: each token `eko` → sirket +1, isci +.5; `egi` → ogrenci +1; `sag` → emekli +1; `eko` on land `ada`/`col` → ciftci +.5.
  - A group dropping below 25 pushes a `news` card `"<Grup> sokakta"` once per crossing (flag in `G.grpLow`).

- [ ] **Step 1: Failing test "groups".** Fresh `Sim.create('T1','yok')`: `G.grp` has 5 keys at 55, `G.v.cult === 30`; `Sim.choose` on a synthetic card with `fx:{isci:-40}` drops isci to 15 and the next `beginTurn` returns a card titled `İşçiler sokakta`; after 3 turns with all groups forced to 90, `G.appr` rises toward 90 (strictly greater than before).
- [ ] **Step 2: Run** → FAIL.
- [ ] **Step 3: Implement** per Interfaces.
- [ ] **Step 4: Run `tests/meclis.mjs` and smoke** → both ok, smoke determinism line `ok:true`.
- [ ] **Step 5: Commit** — "Sim: five social groups and culture power".

### Task 3: Meclis rules — offer, preview, pass, repeal, per-turn effects

**Files:**
- Modify: `index.html` (Sim: new functions, `beginTurn`)
- Test: `tests/meclis.mjs`

**Interfaces:**
- Consumes: `PARTS`, `lawText`, `G.grp`, `G.seats`.
- Produces (exported):
  - `meclisDue(G) -> boolean` — `G.t % 2 === 0 && !G.over`.
  - In `beginTurn`, when `meclisDue`: `G.meclis = { offer: { kimden:[id,id,id], kime:[…], nasil:[…] } }` drawn with `G.rng` (always the same draw order), else `G.meclis = null`. Then seats shift: each group's seat share moves toward `seats0 * (0.75 + grp/200)` by at most 5 seats, renormalised to 100 (integers).
  - `lawPreview(G, pick) -> { text, stance: {groupKey: number}, yes: number, tags: string[] }` with `pick = {kimden, kime, nasil}`. Formula: `stance[g] = Σ part.grp[g]`; `yesFrac[g] = clamp(.5 + stance[g]*.12 + (G.grp[g]-50)/250 + (pick has 'kultur' tag ? G.v.cult/1000 : 0), 0, 1)`; `yes = round(Σ seats[g]*yesFrac[g])`. No rng.
  - `passLaw(G, pick, repealIdx|null) -> { passed, yes, law }` — if `G.laws.length === 4` and `repealIdx == null` → throws; repeal first (move to `G.lawHist` with `out: G.t`, apply reversed `grp` reaction ×1 of the removed law's stance); `yes += round((G.rng()-.5)*8)`; passed if `yes > 50` → push `{ id: kimden+'|'+kime+'|'+nasil, parts:[…], t: G.t }` to `G.laws` and `G.lawHist`, apply each part's `now` fx and queue its `d`; failed → `appr -3, stab -2`. Logs `Meclis: "<text>" — kabul|ret`.
  - `skipMeclis(G)` — no effect besides clearing `G.meclis`.
  - In `beginTurn` before cards: apply every law in `G.laws` — sum of its three parts' `turn` fx.
- [ ] **Step 1: Failing tests "meclis".**
  - `meclisDue` true on t=2,4 and false on t=1,3.
  - Same seed ⇒ identical `G.meclis.offer` across two runs; offer has 3 distinct ids per column, all from that column.
  - `lawPreview` returns the same `yes` twice and differs when `G.grp.isci` changes by 40.
  - After `passLaw` succeeds, `G.laws.length === 1` and the next `beginTurn` changes state by exactly the summed `turn` fx (compare a run with and without the law on the same seed for `cash`).
  - With 4 laws, `passLaw(G, pick, null)` throws; `passLaw(G, pick, 0)` leaves `G.laws.length === 4` (if passed) and `G.lawHist` has an entry with `out`.
  - `skipMeclis` with 4 laws changes nothing in `G.v`, `G.cash`, `G.appr`.
- [ ] **Step 2: Run** → FAIL.
- [ ] **Step 3: Implement** per Interfaces.
- [ ] **Step 4: Run tests and smoke** → ok.
- [ ] **Step 5: Commit** — "Sim: Meclis offer, vote, per-turn law effects".

### Task 4: Recording and replay

**Files:**
- Modify: `index.html` (`replay`, `RUN_KEY`, `REC`, `saveRun`, `runTurn` resume branch)
- Test: `tests/meclis.mjs`, `tests/smoke.mjs`

**Interfaces:**
- Consumes: `passLaw`, `skipMeclis`, `meclisDue`.
- Produces: turn record `{ c, l, a, m }` where `l = { k, m, n, r } | 'pas' | null` (k/m/n part ids, r repeal index or null). `Sim.replay` applies `l` after the turn's cards and before `alloc`. `RUN_KEY = 'baskan-sensin-run-v10'`. Resume: if `P.l` exists the Meclis phase is skipped and the stored decision applied once.

- [ ] **Step 1: Failing test "replay".** Play 8 turns choosing the first offered parts each Meclis; `Sim.replay(seed, perk, TURNS)` gives identical `G.laws`, `G.grp`, `G.cash`, `G.appr`. Also: a `TURNS` list whose current-turn record already has `l` and is resumed applies the law exactly once (`G.lawHist.length` unchanged by resume).
- [ ] **Step 2: Run** → FAIL.
- [ ] **Step 3: Implement.** Update smoke's board replay check to include Meclis decisions.
- [ ] **Step 4: Run tests and smoke** → `board replay check … "ok":true`.
- [ ] **Step 5: Commit** — "Meclis decisions recorded and replayed; run key v10".

### Task 5: Mirror data

**Files:**
- Modify: `index.html` (Sim)
- Test: `tests/meclis.mjs`

**Interfaces:**
- Consumes: `G.laws`, `G.lawHist`, `NAMES`, `PRECEDENTS`, `PARTS`.
- Produces: `mirror(G) -> { axes: {sert, yumusak, kultur, akademi, bilgi, ekonomi}, name, line, groups: [{ k, n, delta }], laws: [{ text, t, out? }], precedent: {title, works, stumbles} | null }`.
  - `sert = clamp(v.mil*.6 + G.hard*6)`, `yumusak = clamp(v.rep*.6 + G.soft*6)`, `kultur = v.cult`, `akademi = v.tech`, `bilgi = v.intel`, `ekonomi = v.econ`, all rounded 0–100.
  - `name`: most frequent `kime` tag + most frequent `nasil` tag among laws in force (ties → earlier law) → `NAMES.kime[tag] + ' ' + NAMES.nasil[tag]`; no laws in force → `NAMES.fallback`.
  - `line`: strongest and weakest axis in one sentence, e.g. `Kültürle güçlü, ordusu zayıf.` (table of 6×6 short phrases in `content/laws.js` as `AXIS_WORDS`).
  - `groups[].delta = round(G.grp[k] - G.grp0[k])`.
  - `precedent`: highest tag overlap between all `lawHist` part tags and `PRECEDENTS[].tags`; overlap 0 or no laws → `null`.
- [ ] **Step 1: Failing tests "mirror".** Zero laws → `name === 'Kararsız Cumhuriyet'`, `precedent === null`, all axes integers in 0..100. After passing a koop + ortak law → `name` contains the koop noun; `precedent` not null; deltas match `G.grp - G.grp0`.
- [ ] **Step 2: Run** → FAIL.
- [ ] **Step 3: Implement.**
- [ ] **Step 4: Run** → ok.
- [ ] **Step 5: Commit** — "Sim: mirror() for the end-of-run portrait".

### Task 6: Meclis and Ayna UI

**Files:**
- Modify: `index.html` (CSS block before the `/* v3.19 readability pass` marker; `runTurn`; new `meclisPhase()`; `endGame`; budget phase group strip; phase banner list)
- Test: `tests/meclis.mjs` (browser part), `tools/visual_audit.mjs`

**Interfaces:**
- Consumes: `meclisDue`, `G.meclis`, `lawPreview`, `passLaw`, `skipMeclis`, `mirror`, `GROUPS`.
- Produces: `meclisPhase() -> Promise<void>` called in `runTurn` as `if (Sim.meclisDue(G)) { if (P && P.l) applyStored(P.l) else await meclisPhase(); }`; DOM ids for tests: `#meclis`, `.mpart[data-id]`, `#mSubmit`, `#mSkip`, `.mrepeal[data-i]`, `#ayna`, `#aynaName`.
  - Meclis sheet (taslak ekran 3): SVG half-circle of 100 seats coloured by `lawPreview` per group (yes green / no red / undecided grey), live sentence, support/anger chips per group and +/− power chips (no numbers), `Meclise sun` disabled until one part per column; when `G.laws.length === 4` a repeal row appears and one must be chosen before submit. Result reuses `playOutcome` language (confetti on pass, tomato on fail). Phase banner text `Meclis Toplandı`; `World.look` on the palace until Task 8 adds the building.
  - Budget phase: a strip of five group chips with a satisfaction ring.
  - Ayna (taslak ekran 4) at top of the end overlay: hexagon SVG of `axes`, `name`, `line`, group delta bars, laws list, precedent block (hidden when `null`), button `Başka bir düzen dene` that starts a new run.
- [ ] **Step 1: Failing browser test "meclis ui".** Start a run, auto-play to t=2, expect `#meclis` visible; click first `.mpart` in each column, `#mSubmit` enabled, click → a log entry starting `Meclis:`. Force `G.over='iflas'` right after a pass and call end → `#ayna` visible and `#aynaName` non-empty and the passed law listed. No page errors.
- [ ] **Step 2: Run** → FAIL.
- [ ] **Step 3: Implement.**
- [ ] **Step 4: Run test, smoke and `node tools/visual_audit.mjs`** → ok, no overflow at 390/400 px.
- [ ] **Step 5: Screenshot check** of Meclis and Ayna at 390 px (deviceScaleFactor 1), fix once if anything overlaps.
- [ ] **Step 6: Commit** — "UI: Meclis phase and Ayna".

### Task 7: Culture on existing cards

**Files:**
- Modify: `content/events.js`, `content/events_ada.js`, `content/events_anadolu.js`, `content/events_col.js`, `content/crises.js` as needed; rebuild `index.html`
- Test: `tests/meclis.mjs`

**Interfaces:** Consumes `G.v.cult`. Adds `cult` (+2 … +5, or −2 … −4 for censorship/cancellation) to 15–20 culture options: festival, sinema, sarki, muze/antik, heykeltras, turizm, kanal (belgesel), dans, kus festivali, olimpiyat, and land-specific cultural cards.

- [ ] **Step 1: Failing test "culture cards".** At least 15 options across `EV` have a `cult` fx; the `festival` "Destekle" option has `cult > 0`; the `sinema` censorship option has `cult < 0`.
- [ ] **Step 2: Run** → FAIL. **Step 3: Edit content, rebuild.** **Step 4: Run** → ok, `validate_content` ok.
- [ ] **Step 5: Commit** — "Content: culture effects on cultural cards".

### Task 8: Balance

**Files:**
- Modify: `tools/balance.mjs`, `content/laws.js` (numbers only)

**Interfaces:** Each policy gains `law: G => ({k,m,n,r}) | 'pas'`. New Meclis policies on top of `smart`: `piyasaci` (prefers parts tagged `piyasa`), `devletci` (`devlet`), `karisik` (rng pick), `smartlaw` (max `lawPreview.yes`). Report adds: pass rate per policy, efsane per policy, average end `cult`, average laws in force.

- [ ] **Step 1: Add policies and report lines;** run `NODE_PATH=$(npm root -g) node tools/balance.mjs --runs 600`.
- [ ] **Step 2: Tune `content/laws.js` numbers** (and vote formula constants only if needed) until every Global Constraints balance target holds. Record the final table in the commit message.
- [ ] **Step 3: Run smoke and `tests/meclis.mjs`** → ok.
- [ ] **Step 4: Commit** — "Balance: Meclis policies within targets".

### Task 9: Visuals (parallel, not blocking)

**Files:**
- Create: `assets/models/meclis.glb`, `assets/models-web/meclis-tex0.jpg`, `assets/groups/{isci,sirket,ciftci,ogrenci,emekli}.webp`
- Modify: `design/meshy-komutlar.md` (Meclis prompt), `design/flow-hazir-komutlar.md` (five group prompts), `index.html` (`MODEL_LIST`, `MODEL_GEO`, `applyModels` placement, `GROUP_ART`), `tools/build_models.py`/`tools/split_models.py` runs

**Interfaces:** `World.focusMeclis()` used by `meclisPhase` instead of the palace look; `GROUP_ART[k]` used by the group strip and Ayna bars, falling back to the current emoji/initial chip.

- [ ] **Step 1: Meshy Meclis building** (preview 20 + refine 10 credits; paper-diorama style; no religious, party or national symbols), compress with the existing chain (resize 1024 → jpeg 90 → weld → quantize), check PSNR ≥ 40 dB vs original.
- [ ] **Step 2: Group portraits** from the user's Flow output, background removed with the existing edge flood-fill, 256 px webp.
- [ ] **Step 3: Wire in, run smoke and the model check script** → `modelInfo` reports the Meclis model placed; no errors.
- [ ] **Step 4: Commit** — "Visuals: Meclis building and group portraits".

### Task 10: Release

**Files:** Modify `index.html` (version label `sürüm 3.25` → `sürüm 4.0`).

- [ ] **Step 1: Run** smoke, `tests/meclis.mjs`, `tools/visual_audit.mjs`, balance (600 runs) → all ok, targets met.
- [ ] **Step 2: Commit and push** to `claude/admiring-ptolemy-ao39dl`.
- [ ] **Step 3: Publish** `index.html` to https://claude.ai/artifact/8XUWbVouPDCNkjthTDmjUn, passing `files` only for new textures (`models/meclis-tex0.jpg`) and group images; never JSON with `data:` URIs.
