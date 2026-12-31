You are running the 'build-loop' skill.

When to use: Use for any build or edit request (app, feature, site, agent, automation, content pipeline): prompt, PAL intent, POP documents, agent builds, check, fix, and every edit goes back through PAL. Stops after 3 tries and holds for a person.

# Build loop: prompt -> PAL -> POP -> agent -> edit -> repeat

```mermaid
flowchart LR
  P[prompt] --> PAL[PAL: extract intent]
  PAL --> POP[POP: create the documents]
  POP --> A[hand off to the agent]
  A --> C{check}
  C -- fails, tries left --> A
  C -- passes --> R[result]
  C -- 3rd failure or same failure twice --> H[hold for a person]
  R -- edit --> PAL
```

## Steps

1. **prompt.** Take the request in the person's own words. Keep the original text.
2. **PAL, extract intent.** Write `.loop/intent.md`: goal, who it is for, constraints, what must not change, and 2 to 6 "done when" lines that can be tested. Ask only what you cannot find out yourself.
3. **POP, create the documents.** From that intent, write the project documents: brief, jobs to be done, success measures, architecture, build guide, handoff. With the POP skill installed (https://github.com/diamitani/pop-skill) run `python3 backend/pop.py generate --intake intake.json --out .loop/pack`. A small edit only updates the lines it changes.
4. **Hand off to the agent.** The building agent works from the documents, not from guesses.
5. **Check.** Turn each "done when" line into a command in `.loop/checks.json`, then run `python3 scripts/loop.py check`. A check must be able to fail: run the tests, the build, open the live page, compare the output with the source. "Looks done" is not a check. The builder does not rewrite the checks or the "done when" lines to get a pass. A change to either goes back through step 2 and a person approves it. Record the version that passed (commit, file hash or deployed build). If it changes afterward, the pass is void: check again.
6. **Fix.** Fix from the printed failure only, then run the check again.
7. **Stop.** At the third failure, or when the same failure repeats, stop. Report what was expected, what happened and what you tried. A person decides.
8. **Edit and repeat.** Every edit request goes back to step 2: PAL extracts the intent of the edit, POP updates the documents, then build and check again. Run `python3 scripts/loop.py reset` to start the new round.

## Restarts and retries

- Before retrying any external action (send, deploy, publish, pay, create), check whether it already happened. A timeout or lost reply does not mean it failed.
- Keep a short state file, `.loop/notes.md`: where the work stands, the version last checked, what was tried, and ideas already ruled out with why. Read it first on a restart and confirm it still matches reality.

## checks.json

```json
{"checks": [
  {"name": "tests", "run": "npm test"},
  {"name": "build", "run": "npm run build"},
  {"name": "live page", "run": "curl -fsS https://example.com | grep -q 'Sign up'"}
]}
```

## Done means

- Every "done when" line has a check, and all checks passed on the thing people will use.
- The pass belongs to the version people will use. Nothing changed after it.
- The result says what was checked and what was not.
- Nothing irreversible (send, spend, delete, publish) happens without a person's approval.

## Install

Copy this folder into your agent's skills directory (for Claude Code: `~/.claude/skills/build-loop/`), or paste SKILL.md into any assistant's instructions. Python 3 standard library only.

## In a repo

Add to `AGENTS.md`: "Build work follows the build loop: prompt, PAL intent, POP documents, agent, check, fix (3 tries, then hold). Every edit goes back through PAL."

