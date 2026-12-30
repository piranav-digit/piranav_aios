# Prompt — Piranav-work Daily Work Log Update

**Category:** documentation
**First used:** 2026-12-08 (PWORK-LOG-2026-12-08-001)
**Repo:** `piranav_aios/Piranav-work/` → `ledsone-tech/Piranav-work` (branch `main`)

---

## Prompt

Update the Piranav-work daily work log repo with every session completed since the last logged date.

1. **Find the gap.** Run `git log` inside `piranav_aios/Piranav-work/` and list existing `YYYY-MM-DD.md` files per project folder. Compare with `piranav_aios/closure/README.md` and `git log` of the main `piranav_aios` repo to find sessions not yet logged.
2. **Source of truth.** For each unlogged session, read its closure row, evidence file, and report (if any). Do not invent detail — every statement must trace to an AIOS file.
3. **Write the log.** One file per project per day: `website/<STORE FOLDER>/YYYY-MM-DD.md` (Shopify stores) or `dm-dashboard/YYYY-MM-DD.md`. Follow the existing format:
   - `# <Project> — Work Log YYYY-MM-DD`, Project / Store / Type header lines
   - What Was Done, Files Changed table (or Findings for audits), Status / Pending, AIOS Evidence + AIOS Prompt paths
4. **Copy changed source files** into `website/<STORE FOLDER>/YYYY-MM-DD/<theme path>` (e.g. `assets/product.css`) when theme/code files changed. For audits/reports, copy the `.md` report (and `.docx` if one exists) into the store folder.
5. **New store folder** → add a `.gitkeep` and a row in `README.md` folder table.
6. **No secrets / PII.** Do not copy `.env`, tokens, customer names/emails, or unredacted screenshots.
7. **Commit** inside `Piranav-work/` with message `work-log(YYYY-MM-DD): <summary>`. **Do NOT push** unless Piranav explicitly says "push". Before pushing: `git pull`, confirm `git remote -v` = `ledsone-tech/Piranav-work`, and tell Piranav: "Pushing Piranav-work — select **ledsone-tech** in the GitHub account popup."

## Expected output
- New dated log files + copied source files in `Piranav-work/`
- Local commit hash in Piranav-work
- AIOS evidence + validation + closure row in `piranav_aios/`

---

## Variant B — Staff home page (cppc-sandbox-viewer) daily report + job checks (added 2026-12-30, STAFF-HOMEPAGE-2026-12-30-001)

Use when Piranav shares the staff home page (`https://cppc-sandbox-viewer.vercel.app/tech/piranavan`, sign-in by work-email code, so Claude cannot fetch it — ask for a PDF/screenshot) or the matching Discord "Company Brain Bot" check.

1. **Read the page** from the PDF/screenshot: job line, job cards (checks), My day, Your daily report (date shown top-right = the report the note box attaches to), missing-day banner, 7/14/28-day numbers.
2. **Answer job checks:** the "Is the job line right?" check needs Piranav's own confirmation of the job line. Dashboard: tick "I opened it and checked" → Yes. Discord reply: `right` / `wrong A` (cannot sign in) / `wrong B` (wrong job line) / `wrong C` (job missing) / `skip`.
3. **Draft day reports from AIOS only:** for each missing date run `git log --since/--until` in `piranav_aios/`, in `Piranav-work/`, and in `dm-dashboard/` with `--author=Piranav` (exclude other people's commits), and read the `closure/README.md` sessions for that date. No invented work. Days with no records → say so (holiday / write from memory).
4. **Fit the box limit:** text boxes cut at about 400 characters → give one-paragraph versions of about 320 characters or less per day.
5. **Right box per day:** "Anything missing?" adds a note to the report date shown in that card only. Today goes in **My day** → Send my day. Past missing days go in the usual daily report tool ("where you do it now"), not on this page.

**Expected output:** check answer, paste-ready texts for each day of about 320 characters or less, an evidence + validation file and a closure row.
