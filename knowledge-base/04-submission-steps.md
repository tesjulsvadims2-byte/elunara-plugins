# Submission steps: package → published

Checked 2026-11-29 (R-000, Part B). Dashboard: https://platform.openai.com/plugins

## Elunara account status (2026-11-30)
- One OpenAI account owns all Elunara plugins. Developer identity verified as **Individual** on 2026-11-30, so listings show the owner's verified personal name.
- The old plugin ID `plugins_6b0c14fa39148191b344de8bbab79005` is a private draft made with Plugin Creator in ChatGPT. It was never uploaded on the Platform, so every Elunara plugin, Numerology included, is a **first submission**.

## One-time setup (per OpenAI account)
1. Sign in with the account that will own all Elunara plugins. Use one account for all of them.
2. Verify a developer identity: Settings → Organization → General → Verifications.
   - **Individual** — solo developer. Listing shows your verified personal name.
   - **Business** — registered company; needs company documents. Listing shows the company name.
   - Unverified names are rejected.
3. Make sure you are an organization owner, or have Apps Management Write.

## First submission (new plugin)
1. Validate and package locally (`03-build-steps.md` step 7).
2. Dashboard → **Upload new or existing plugin** → drop the `.zip`.
3. **Complete automated checks** — fix blocking findings, re-upload a revised ZIP if needed.
4. Pick the verified developer identity. Check every listing field, icon, category, countries, URLs.
5. Complete attestations truthfully.
6. **Submit for review.** No timeline is published. Don't contact support to speed it up.
7. When approved, click **Publish plugin** (publishing may be a separate step).

## Update (new version of an existing plugin)
1. Keep `name` identical. Bump `version`.
2. Package a new ZIP.
3. Open the existing plugin → **Upload plugin to make changes**.
4. Resolve findings → submit for review → **Publish plugin**. This replaces the previous version.
5. If a review is already running, don't cancel it to upload — wait unless the old version has a blocking problem.

## If rejected
- Read the email. Fix the cause. Upload a new version (new version number).
- To appeal, reply to the rejection email with your reasoning.
- Log the cause in `08-lessons-learned.md`.

## After publishing
- Check the listing renders (name, subtitle, icon, starters).
- Run the conversation tests on the live version.
- Check website analytics for `utm_source=chatgpt` traffic.
