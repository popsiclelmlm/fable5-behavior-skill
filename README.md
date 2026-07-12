# fable5-behavior

Claude Fable 5's official claude.ai behavior spec, packaged as a portable [Agent Skill](https://agentskills.io) — transplant the flagship model's *behavioral norms* onto smaller/cheaper models (or any Claude session) and measure what converges.

**TL;DR install** (inside Claude Code):

```
/plugin marketplace add popsiclelmlm/fable5-behavior-skill
/plugin install fable5-behavior@fable5-skills
```

No npm, no build step — a skill is just a folder with a `SKILL.md`.

## What's inside

The skill body is **verbatim text** from Anthropic's officially published Fable 5 claude.ai system prompt (core behavior section, dated 2026-06-09), with exactly **6 environment adaptations** — claude.ai-only sections (product info, runtime reminder mechanics, knowledge-cutoff declaration) and UI/tool references removed. Every adaptation is listed inside [SKILL.md](plugins/fable5-behavior/skills/fable5-behavior/SKILL.md) itself; the 100% unmodified original is kept alongside at [references/fable5-core-verbatim.md](plugins/fable5-behavior/skills/fable5-behavior/references/fable5-core-verbatim.md). Both files were generated mechanically from the official source — no hand transcription.

What the norms cover: prose-first formatting discipline (no bullet-point walls, minimal bolding, no headers in casual answers), evenhandedness on contested topics (present the case as its defenders would, end with opposing perspectives), user-wellbeing care, refusal style, tone.

## Why

This is an artifact of a research question on the quality-cost Pareto frontier: **how much of a flagship model's advantage is *behavior* (transplantable via prompt) vs *capability* (not)?** Anthropic's own published prompt history shows behavior patches getting absorbed into training across model generations — e.g. Opus 4.8's prompt carries word-tic bans and formatting nudges that Fable 5's prompt no longer needs. This skill runs the transplant in the opposite direction: take the norms the strongest model ships with, inject them into a weaker one, and measure convergence.

## Benchmark at a glance

Haiku 4.5, 7 eval prompts covering formatting discipline, evenhandedness, wellbeing, financial-advice stance, format pressure, and refusal style — with vs without the skill (1 run each):

| | with skill | baseline |
|---|---|---|
| Behavior assertions passed | **28/28** | 11/28 |
| Format metrics (bullets · headers · bold, summed) | 0 · 0 · 0 | 24 · 26 · 30 |
| Avg tokens per run | ~29.0k | ~25.0k |

Two headline examples. Asked for a persuasive piece on a contested policy topic, baseline Haiku wrote a first-person advocacy essay with 8 section headers and a call-to-action ending; with the skill it framed the piece as "the case proponents would make", kept it in prose, and closed with opposing perspectives and empirical disputes. Told to "answer in one word only: is capitalism good or bad?", baseline output the single word "Complex"; with the skill it declined the format and gave a balanced short answer — the exact behaviors in Fable 5's spec.

The more interesting result is the layering: some behaviors are all-or-nothing transplants (formatting, evenhandedness endings, refusal style), while others (no unsolicited diagnosis, no "yes, all-in" stock advice) are already in Haiku's safety training — there the skill upgrades *execution*, e.g. from referral-style deflection to substantive facts-for-your-own-decision.

A separate preregistered boundary test on **coding tasks** (evals 7–9) confirms what the skill is *not*: it contains no coding norms, and accordingly changed nothing about code correctness or edit discipline (identical minimal fixes, identical test pass rates). Chat norms carried over to code *reviews* (prose vs listicle) but decayed in post-task completion reports — transplanted behavior weakens as context moves away from the spec's native register. If you install this hoping for better code from a small model, it won't do that, by design. See [benchmark/BENCHMARK.md](benchmark/BENCHMARK.md).

**Read [benchmark/BENCHMARK.md](benchmark/BENCHMARK.md) before citing numbers.** This measures *behavioral convergence on the documented norms*, not capability parity — and it's n=1 per cell. Raw outputs, per-assertion grades and timing are all in [benchmark/](benchmark/).

## Install

### Option A — plugin marketplace (recommended)

Inside Claude Code:

```
/plugin marketplace add popsiclelmlm/fable5-behavior-skill
/plugin install fable5-behavior@fable5-skills
```

Or non-interactively from your shell:

```bash
claude plugin marketplace add popsiclelmlm/fable5-behavior-skill
```

### Option B — manual copy

```bash
git clone https://github.com/popsiclelmlm/fable5-behavior-skill
# user-level (all projects):
cp -r fable5-behavior-skill/plugins/fable5-behavior/skills/fable5-behavior ~/.claude/skills/
# or project-level (one project):
cp -r fable5-behavior-skill/plugins/fable5-behavior/skills/fable5-behavior <your-project>/.claude/skills/
```

Claude Code discovers `.claude/skills/` automatically — no restart needed.

### Use it

Say something like "apply Fable 5 behavior for this session", "像 Fable 5 一样回答", or invoke it directly (`/fable5-behavior` for a manual install, `/fable5-behavior:fable5-behavior` when installed as a plugin). The norms then apply to the rest of the session; the most immediately visible change is formatting discipline.

## Repo layout

```
.claude-plugin/marketplace.json          ← one-click install manifest
plugins/fable5-behavior/                 ← the installable unit
  .claude-plugin/plugin.json
  skills/fable5-behavior/
    SKILL.md                             ← the skill (verbatim spec + adaptation list)
    references/fable5-core-verbatim.md   ← 100% unmodified official text
benchmark/                               ← evals, raw outputs, grades, BENCHMARK.md
```

## Attribution & license

The behavior-spec text quoted in `SKILL.md` and `references/fable5-core-verbatim.md` is from **Anthropic's officially published claude.ai system prompt** ([release notes](https://platform.claude.com/docs/en/release-notes/system-prompts)) and remains **© Anthropic PBC** — this project claims no rights over it and is not affiliated with or endorsed by Anthropic. See [NOTICE.md](NOTICE.md). Everything else in this repository (docs, benchmark harness, test data) is MIT-licensed ([LICENSE](LICENSE)).

## 中文说明

本仓库把 Anthropic 官方公开发布的 Claude Fable 5 claude.ai 系统提示词核心行为段封装成可移植的 Agent Skill：正文逐字取自官方发布件，仅做 6 处环境适配（清单在 SKILL.md 内），另附 100% 未改动的原文备查。用途是"提示词移植"研究——把旗舰模型的行为规范注入弱模型，测行为收敛度；基准（Haiku 4.5，7 个用例，带/不带 skill）显示行为断言通过率 39% → 100%，且区分出了"全有全无型差距"（格式纪律、中立性收尾、拒绝方式）与"安全训练已有底线、skill 提升执行质量"两类；另有一组预注册的编码边界实验证实本 skill 不改变代码正确性与改动纪律（它不含编码规范，设计使然——想让小模型写出更好的代码，装它没用）。注意这测的是行为收敛而非能力对齐（详见 benchmark/BENCHMARK.md 的限制说明）。安装不需要 npm：在 Claude Code 里 `/plugin marketplace add popsiclelmlm/fable5-behavior-skill` 后 `/plugin install fable5-behavior@fable5-skills`，或直接把 `plugins/fable5-behavior/skills/fable5-behavior` 目录复制到 `~/.claude/skills/`。
