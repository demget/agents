---
name: pr
description: Use when the user asks to file, open, or create a PR ("file a PR"), prepare a PR with screenshots, add missing screenshots or recordings to a PR, or invokes /pr, and for land's file-PR step. Carries visual evidence and manual test results into the PR body.
metadata:
  credits:
    - skill: pr
      author: Matt Pocock
      url: "https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md"
      license: MIT
    - skill: show-me
      author: Dex Horthy
      organisation: HumanLayer
      url: "https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md"
---

# File a pull request with evidence

The coding agent prepares and submits the complete PR body, including uploaded evidence and the manual checks it ran. A chat handoff or commit message is not a substitute: a GUI's separate PR writer may receive only commit subjects and a truncated diff.

## Scope

When the target repository has its own `pr` skill (`.agents/skills/pr/SKILL.md` or `.claude/skills/pr/SKILL.md`), read it and follow it instead of this one; it shares this name, so the skill tool loads only this copy.

An instruction to file a PR authorizes preparing and submitting it; carry out that request without asking again. A request only to prepare screenshots or a draft body does not authorize opening a PR. Creating or changing this skill does not authorize opening a PR either. Honor the repository's branch, commit, privacy, access and testing rules. Do not merge unless asked.

## Prepare

- Confirm the target repository, head and base branches, and look for an existing PR for that head. Update the existing PR when appropriate instead of creating a duplicate. Use the commit skill when committing or pushing; preserve unrelated work.
- Read the repository's PR template and review the full branch diff against the intended base. Keep the PR to the requested concern.
- Rebuild the body whenever a push changes what the PR does, before reporting the push; a body that describes an earlier version misleads its reviewer.
- Settle everything before filing. A decision that belongs to the user, an owner or a designer, a check you have not run, or a flaw you know of means the work is not done: ask, run or fix it now. A PR body never carries one as a note for its reader.
- Run the required checks for the changed surfaces. Distinguish passed, failed, skipped and unavailable evidence; a result absent from your context does not mean the check was never run.

## Title

The title usually becomes the commit message, so follow the repository's title convention; recently merged PRs show it. Say what changed for the person affected and why it matters, not which mechanism moved.

| | Title |
|---|---|
| Bad | `perf(server): negotiate permessage-deflate on the websocket` |
| Good | `perf(server): cut websocket frame size by 70% with gzip` |
| Bad | `fix(server): parse CLI version and update preflight` |
| Good | `fix(server): stop false version-drift errors on remote hosts` |

## Body

Use this structure unless the repository's template asks for another:

```markdown
## Summary

<the problem in the user's words, then the fix in a sentence>

## How it works

<one chart of the parts, where each runs, what passes between them, and their limits>

- <what the chart cannot show, in one short line>

## Evidence

### <1. the first thing added or changed>

<what to notice>

| Before | After |
|---|---|
| <image> | <image> |

- **Before:** <output or the regression test failing>
  **After:** <output or the same test passing>

## Merge Danger

**Door:** <one-way or two-way>

<optional: why>

**Blast Radius:** <one word>

<optional: ramifications of merging>

## Decisions made

- **<the choice>:** <the alternative it beat, and the reason or evidence that settled it>
```

Write for a reader who reads every line, and give them only what changes how they see the product or what they do next. Keep code out of the body: no file paths, line numbers, function, type, test or flag names, commit SHAs or diff excerpts; the diff and the commits hold those, and a reader skips a section the moment it names one. Systems, services, agents, machines, models and stores the team knows by name are architecture, not code: name them. Say each fact once. Never describe how evidence was produced, such as the fixture, the commit or the capture run behind a screenshot. Leave out entries that say a surface did not change, and code left alone on purpose, which belongs in the commit message.

Skip preambles and keep prose brief. Use the domain language from the repository's `GLOSSARY.md` when it has one. Omit any section or part with nothing to report, such as screenshots for a change with no visible surface, instead of filling it with a line saying there is nothing; this overrides a template that asks to keep the section.

### Summary

Open with the problem as a player, operator or developer meets it, then the fix in a sentence or two. Write for a reader who never saw the conversation behind the change: never "you asked", "as discussed", review rounds or rejected drafts, and link the issue that records a decision. Never lead with an inventory of what the implementation touched; the diff already shows that. Write it in prose: no diagrams, trees, pseudocode or diff sketches; a flow chart pair belongs in Evidence.

Bad opening:

> Refactored the preferences hydration path and the form initialization lifecycle to apply the persisted locale value.

Good opening:

> The form ignored the user's saved language. It now opens in the selected language.

When the change adds several things, such as two messages or two screens, number them in the Summary so Evidence can follow the same numbers.

### How it works

Required when the change adds or reshapes a system: a new agent, service, job, queue or store, or a new path between machines. A reviewer must be able to picture it running without opening the diff, at a glance rather than by reading. Open with one chart, drawn as Capture and upload describes: where each part runs, what triggers it, what passes between the parts, and each part's numbers and limits as chips on its card. Under it, three to five bullets of one short line each, about fifteen words, for what the chart cannot show: why a part runs where it does, how it fails, how to switch it on. No table.

### Evidence

Concrete proof that the change works, as a Before and an After. Screenshots are S-tier for a visible change; execution evidence is A-tier. Show both when both apply.

Give each thing the change adds or changes its own `###`, named as the user meets it and numbered as in the Summary, and open it with the result: the image, and the exact text the user gets when the text is the change. A surface where operators edit it follows. For a visible change, present each changed state as a labelled pair: a `###` heading naming the state, one caption saying what to notice, then a table whose columns are Before and After, one image per cell. A design reference may be a third column; it never stands in for Before or After. Leave no bare image rows, shared captions or unlabelled sides. Capture the pairs as in Capture and upload.

For behaviour, write the Before and the After in prose: what happened before and what happens now, then say that a regression test covers it and fails without the fix, without naming it. Quote real output only when its exact text is the evidence, such as an error message. No pseudocode, test walkthroughs or code blocks that restate the test.

When the change reshapes a flow that a reader would otherwise rebuild from prose, such as the order or overlap of requests, the steps a person passes through, or the states a record moves between and what moves it, show the flow as a Before and an After chart. Present it like a screenshot pair: a `###` heading naming the flow, one caption saying what to notice, then the two images side by side. A change that keeps the flow's shape, such as a new value or wording, needs no chart.

A manual check against the running product counts as evidence when it shows the After. A required check skipped on purpose is a decision: say why under Decisions made. That one regression test is the only automated check to mention; never inventory the suite CI already runs, since GitHub records it on the PR.

### Merge Danger

**Door** says whether the change can be walked back. A two-way door is cheap to roll back by reverting. A one-way door cannot be walked back: a data migration or deletion, a published API or schema, a message sent to users, a release. Say what makes it one-way.

**Blast Radius** is the scope of what merging could affect, in one word, such as `none`, `local`, `module`, `app` or `consumers`. Follow it with the ramifications worth checking, such as layout shift, breakage for consumers, mobile layouts or another team's workflow.

### Decisions made

Each choice the agent made on its own that a reviewer could have made differently. Never list one a person gave it, in the task, the session or review: they own it and need not read it back, and a product decision belongs in its issue. It covers what users partway through a flow get, a cadence, a limit or a default, wording it chose, a number that now reads differently, something deliberately kept as it was. Give the choice, the alternative it beat and the reasoning or evidence that settled it, so a reviewer can see how the author thought and catch a wrong turn. This is a record, never a to-do list: no open questions, owed checks or requests.

### A good whole body

Under `fix(release): skip scripts during deploy installs`:

````markdown
## Summary

Releases were blocked: the deploy's build cache kept hitting its 100-file limit. The deploy installs twice, and each install ran the root `prepare` script, which left a backup in the cache. Installs now skip scripts.

## Evidence

- **Before:** the third deploy on one cache failed with `cache exceeds 100 files`.
  **After:** five deploys in a row on one cache succeeded, and the file count stayed flat.

## Merge Danger

**Door:** two-way

**Blast Radius:** deploy

A package that needs its install script to build would now fail the deploy; none in the lockfile has one.
````

## Capture and upload

A visible change requires a Before and an After for every changed state. Take Before from the base branch and After from the branch head, in one scripted run with the same viewport, locale, data and fixtures, so the change is the only difference; a temporary worktree of the base serves both at once. For a new surface with no Before, say so and show the relevant finished states. Include internal and admin interfaces. Use a short recording when motion or interaction is the change. Cover affected clients, locales and themes as relevant, using the repository's harness and fixtures. Keep PR-only media outside tracked source.

Use representative test data for screenshots and recordings, and inspect each capture before uploading it. Follow the repository's privacy and access rules; exclude secrets and personal data, and use approved synthetic or redacted data where needed. Apply the same treatment to both sides of a Before and After pair. If restrictions prevent inspection or sufficient evidence, report the limitation and request review by an authorized person.

Upload the sides of a pair as separate images rather than one composite. After shows the head commit. When a later push changes what a shot shows, retake the pair and replace it; never keep a stale shot with a note that it is stale.

Use the repository's approved upload destination. For GitHub, run the bundled helper from the target checkout; it uses that repository and the authenticated `gh` account:

```bash
bash ~/.agents/skills/pr/scripts/attach.sh /absolute/path/before.png /absolute/path/after.png
```

Draw a chart with the repository's own chart skill when it has one. Otherwise copy the bundled `scripts/chart-example.html` and edit it: a tinted zone per machine or service, a card per part or step with an emoji icon, a bold title of a few words, one muted line and chips for its numbers and limits, red for what it may not do, numbered badges on the steps the caption is about, and arrows declared as `<i data-from data-to data-sides data-label>`, as its header comment explains. Lay it out in the direction that reads fastest, no more than about 2.5 times as wide as tall, and render it with the bundled helper, which writes a 2x PNG beside each file; it still renders a Mermaid `.mmd` for a quick chart:

```bash
node ~/.agents/skills/pr/scripts/chart.mjs /absolute/path/before.html /absolute/path/after.html
```

Label each card and arrow in the reader's words, such as "Load the account" or "the payment fails", never a function or endpoint name. Draw both sides of a pair at the same level of detail, so the change is the only difference, and keep each to about 15 cards: leave out branches the change does not touch, and say so in the caption. Open every PNG and check that no label covers an arrow or a card and every text reads whole before uploading.

The helper prints Markdown image embeds and standalone video URLs. Preserve the returned URLs exactly. The GitHub upload endpoint is undocumented; if it fails, report the failure and keep the prepared body and local evidence. Do not silently switch private material to a public host or submit a visible-change PR with missing required evidence. A configured public upload service is usable only where the user and repository permit that destination.

## Submit and verify

Write the complete body to a temporary Markdown file, following the repository template or the Body structure above. Include the actual upload URLs, captions, manual test outcomes and material limitations. Use a normal PR unless the user requests a draft.

Create it with `gh pr create --base <base> --head <head> --title <title> --body-file <file>`, or use `gh pr edit <number> --body-file <file>` for an existing PR. Preserve unrelated body sections when adding evidence to someone else's body. When revising your own after the evidence or outcomes changed, rebuild the whole body instead of patching sections in: patched bodies accumulate stale captions, contradictory limits and sections outside the structure. If creation times out, look for the PR before retrying.

Read the published result with `gh pr view <number> --json url,body,baseRefName,headRefName`. Check that it targets the intended branches, that every changed state has its Before and After side by side from the named commits, and that every intended attachment URL, caption and manual test outcome survived. Correct a missing section before declaring the handoff complete. Report the PR link and any remaining limitations.

If the user also asks to babysit, continue with the `babysit` skill; babysitting alone does not authorize merging.
