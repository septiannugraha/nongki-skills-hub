---
name: fast-quality-gate
description: Run a seven-stage verification gate before a commit, PR, or deploy — typecheck, lint, unit and end-to-end tests, security and SAST review, API/client error presentation, YAGNI minimalism, and git hygiene. Use when asked to run a full quality check, verify a PR, do a pre-commit audit, or when the user says "/fast-quality-gate", "/gate", or "make sure nothing is broken".
tags: [quality, testing, security, e2e, code-review, pre-commit, yagni]
---

# Fast Quality Gate

A sequential gate that must end 100% green: **0 type errors, 0 lint warnings, 100% tests passing, no leaky error copy, no speculative code, clean staging.** Stop at the first red stage, fix the root cause, and re-run the whole gate from the top — a later stage passing does not excuse an earlier one.

## Trigger

- `/fast-quality-gate`, `/gate`, `/verify-all`, "run the quality gate", "check everything"
- Before finishing a non-trivial feature, a refactor, or a commit/PR/deploy.

## Ground rules

1. **Detect, never assume.** Read the repo's own scripts before running anything (`package.json`, `Makefile`, `pyproject.toml`, `Cargo.toml`, CI config). If the project has no test suite, the report says so explicitly — a missing suite is never reported as a pass.
2. **Green means the code under test is the code you wrote.** Stale builds and stale caches produce lying green results (see Stage 3b).
3. **No verdict without output.** Every stage in the report must cite the command that produced it.
4. **Fix forward.** Never silence a stage (skipping lint, deleting a failing test, `--passWithNoErrors`, blanket `# type: ignore`). If a rule is genuinely wrong, change it in config, in its own commit, with a reason.

---

## The seven stages

### 1. Typecheck & compilation

- **TypeScript**: `tsc --noEmit` (`npm run type-check`, `pnpm typecheck`, `--prefix frontend|backend` as applicable)
- **Rust**: `cargo check --all-targets`
- **Python**: `mypy .` or `pyright`
- **Go**: `go vet ./...`

Check that configs actually cover everything that ships. A `tsconfig.json` with `include: ["src/**"]` silently excludes `e2e/`, `scripts/`, and config files — those files are never typechecked unless you add a second project for them.

### 2. Static analysis & lint

- **JS/TS**: `eslint . --max-warnings 0` (auto-fix trivial spacing with `--fix`, then re-run to confirm)
- **Python**: `ruff check .`
- **Rust**: `cargo clippy --all-targets -- -D warnings`

Warnings are failures. A "0 errors, 47 warnings" run is a red gate.

### 3. Automated tests & regressions

- **JS/TS**: `vitest run` / `jest` / `npm test -- --run` (watch mode is not a test run)
- **Python / Go / Rust**: `pytest` / `go test -race ./...` / `cargo test`

Look at the numbers: suites collected, tests passed, skipped, and the runtime. A suite that "passes" in 0.3s or collects 0 tests is a configuration bug, not a victory.

### 3b. End-to-end tests — only if the project has them

Unit tests plus a manual click-through is not E2E coverage. **Existing suites are frequently invisible**: no npm script, no CI job, config file only.

```bash
# find it before claiming it doesn't exist
ls -d e2e cypress tests/e2e playwright.config.* cypress.config.* 2>/dev/null
grep -n '"@playwright/test"\|"cypress"\|"detox"\|"maestro"' package.json */package.json 2>/dev/null
```

- **Playwright**: `npx playwright test`
- **Cypress**: `npx cypress run`
- **Detox / Maestro**: per project convention

Four traps that make the E2E stage lie:

- **Stale `dist/` = a lying test.** If the suite serves a build via `preview`/`start`, rebuild first: `npm run build && npx playwright test`. Running E2E against yesterday's bundle makes everything green for code you no longer have.
- **E2E outside the app's tsconfig is never typechecked** — see Stage 1.
- **Hardcoded calendar dates rot.** `new Date('2027-03-31')` used as "the future" starts failing on its own the day that date passes, producing failures that are not product bugs. Use relative time (`Date.now() + n * 86_400_000`) or fake timers.
- **Assertions on probabilistic failure are flaky.** Crypto without a MAC (e.g. AES-CBC) fails padding validation roughly 255 times out of 256 — `expect(() => decipher.final()).toThrow()` passes 1 in 256 times regardless of the code being correct. Assert the observable property instead (decrypted output ≠ plaintext).

If no E2E suite exists, write **"no E2E suite present"** in the report. Never leave the row silently blank.

### 4. Security & SAST review

- **Injection**: parameterized queries only (`$1`, `?`, ORM binding). No string interpolation into SQL, shell, or `eval`.
- **Authorization**: every mutating endpoint checks permission and tenant/ownership scope; identifiers are parsed and validated through the shared id validator, never trusted raw.
- **Secrets**: no hardcoded keys, tokens, JWT secrets, fallback credentials, or `DEBUG=true` in anything that ships. `.env.example` gets placeholders, never real values.
- **Transactions & concurrency**: multi-row mutations run in a transaction with the right lock (`SELECT ... FOR UPDATE`), and derived aggregates are recalculated inside it.

Run the project's SAST if it has one (`semgrep`, `gosec`, `bandit`, `npm audit --omit=dev`) and report the command.

### 5. API & client error presentation

Raw technical errors are a product defect, not a debug detail.

- **Never surface raw transport errors** to end users in a toast, modal, or inline message: `"Request failed with status code 500"`, `"Network Error"`, stack traces, or a raw error class name.
- **Backend envelope**
  - success: `{ success: true, message: string, data: T }`
  - failure: `{ success: false, error: { code: string, message: string, details?: unknown } }`
  - guards, middleware, and CORS failures must return semantic status codes (400, 401, 403, 404, 409, 429) with human copy — not a generic 500.
- **Client extraction**: `err.response?.data?.error?.message ?? err.response?.data?.message ?? friendlyFallback` — never `err.message` straight into the UI.
- **401 handling**: an interceptor must not hard-reload or auto-logout when the failing request came from the login form or the login page itself. Otherwise bad credentials look like a session expiry loop.
- **A failure response must answer three questions**: what failed, why (if safe to disclose), and what the user can do next. Reject `{ success: false }` with no message, empty strings, `null`, and the filler set — `"Error"`, `"Failed"`, `"Something went wrong"`, `"Unknown error"` — as the final copy rather than a last-resort fallback.
- **A bare `catch { console.error(e) }` is a dead end**: the user pressed a button, nothing happened, nobody was told. Show a notification, or explicitly degrade with a comment saying why that is safe.

Good copy names the cause and the next action:

```text
✗ Request failed with status code 422
✓ "Akun Anda belum memiliki akses ke modul ini. Hubungi administrator untuk meminta izin."
✗ Something went wrong
✓ "Tidak dapat terhubung ke server. Periksa koneksi internet Anda."
```

Validation errors must name the offending field and the expected input.

### 6. Minimalism / YAGNI audit

Read the diff for complexity that earns nothing:

- **Stdlib first** — `Number.isInteger`, `crypto.randomUUID`, `Array.prototype.at`, `path.join` instead of hand-rolled helpers.
- **Reuse what exists** — don't add a second date parser, id validator, or fetch wrapper next to the one already in the repo.
- **No speculative abstraction** — a single-use wrapper class, a one-implementation interface, a config flag nobody flips, a fallback branch that cannot execute.
- **No pointless re-throw** — `try { … } catch (e) { log(e); throw e; }` adds a frame, not information.
- **Delete before adding** — if the feature can be met by removing code, that is the better diff.

### 7. Git & environment hygiene

```bash
git status --short
git diff --staged
```

- Meta and agent files are **not** staged: `GATES.md`, `.pi/`, `.opencode/`, `.claude/`, `*.log`, `*.dump`, `*.sqlite`, `.env*`, `.venv/`, `node_modules/`. They belong in `.gitignore`.
- The staged diff contains only intentional changes — no debug prints, commented-out blocks, or unrelated formatting churn.
- Commit message follows conventional commits: `<type>(<scope>): <imperative summary>` — e.g. `fix(inventory): keep FIFO recalculation inside the transaction`.

---

## Report format

```markdown
### Fast Quality Gate Report

| Stage | Command | Status | Notes |
|---|---|---|---|
| 1. Typecheck | `tsc --noEmit` | PASS | 0 errors |
| 2. Lint | `eslint . --max-warnings 0` | PASS | 0 warnings |
| 3. Tests | `vitest run` | PASS | 142/142, 0 skipped |
| 3b. E2E | `npm run build && npx playwright test` | PASS | rebuilt first, 19/19 |
| 4. Security | manual + `semgrep --config auto` | PASS | parameterized, scopes checked |
| 5. Error UX | review of api/ + client catch blocks | PASS | envelope + actionable copy |
| 6. Minimalism | diff review | PASS | 0 dead branches |
| 7. Git | `git status`, `git diff --staged` | PASS | clean staging |

**Verdict**: READY TO COMMIT / BLOCKED (stage N)
```

Blocked verdicts name the failing stage, the exact error, and the smallest fix — not a summary of everything that was attempted.
