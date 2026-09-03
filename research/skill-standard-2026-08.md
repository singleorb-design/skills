# Agent Skill Format and Authoring Standards

**Research date:** 2026-08-19  
**Scope:** Current primary-source guidance for portable Agent Skills, OpenAI ChatGPT/Codex skills, and Anthropic Claude Code skills.  
**Method:** Official specifications and vendor documentation only. This report deliberately separates the portable format from host-specific behavior.

## Executive conclusion

For skills that this repository may want to distribute across agent hosts, the governing contract is the [Agent Skills specification](https://agentskills.io/specification). Treat a skill as a directory with a required `SKILL.md`; give that file standard YAML frontmatter with a directory-matching `name` and a trigger-oriented `description`; keep the body concise; and load supporting material through explicit relative references.

OpenAI Codex and Claude Code both state that they follow this open standard. Their discovery paths, UI metadata, invocation controls, subagent execution, shell interpolation, MCP declarations, and other additions are *host extensions*, not portable `SKILL.md` requirements. Keep those additions outside the portable core or isolate them behind an explicitly platform-targeted distribution path.

## Sources and retrieval record

All sources below were retrieved on **2026-08-19**.

1. [Agent Skills specification](https://agentskills.io/specification) ([Markdown source](https://agentskills.io/specification.md)) — portable format, metadata constraints, progressive disclosure, references, validation.
2. [Agent Skills: optimizing skill descriptions](https://agentskills.io/skill-creation/optimizing-descriptions) — first-party trigger-description and evaluation guidance.
3. [OpenAI: Build skills](https://learn.chatgpt.com/docs/build-skills.md) — current ChatGPT/Codex skill authoring and local-discovery guidance.
4. [OpenAI: Build skills for plugins](https://developers.openai.com/plugins/build/skills) and [Skills concept](https://developers.openai.com/plugins/concepts/skills) — OpenAI plugin skill workflow/resource guidance.
5. [OpenAI Codex manual](https://developers.openai.com/codex/codex-manual.md) — locally refreshed on 2026-08-19; consulted sections **Build skills** and **Skills**.
6. [Anthropic Claude Code: Extend Claude with skills](https://docs.anthropic.com/en/docs/claude-code/slash-commands) ([Markdown source](https://code.claude.com/docs/en/skills.md)) — local discovery, Claude-only frontmatter, and portability restrictions.

## 1. Portable baseline: Agent Skills specification

### Required layout and entrypoint

A portable skill is a directory with a `SKILL.md` entrypoint. The entrypoint **must** contain YAML frontmatter followed by Markdown instructions. `scripts/`, `references/`, and `assets/` are conventional optional directories; other files are allowed. [Specification: directory structure and SKILL.md format](https://agentskills.io/specification#directory-structure).

```text
skill-name/
├── SKILL.md       # required: metadata and instructions
├── scripts/       # optional executable code
├── references/    # optional documentation
└── assets/        # optional templates/resources
```

### Portable frontmatter contract

| Field | Status | Normative constraints / intended use |
| --- | --- | --- |
| `name` | Required | 1–64 characters; lowercase `a-z`, digits, and hyphens only; no leading/trailing hyphen or `--`; **must equal the parent directory name**. |
| `description` | Required | Non-empty, 1–1024 characters; state both what the skill does and when to use it. Include task-identifying keywords. |
| `license` | Optional | A license name or reference to a bundled license file. |
| `compatibility` | Optional | If supplied, 1–500 characters; only describe real environmental requirements, such as required packages or network access. |
| `metadata` | Optional | A mapping of string keys to string values for additional client metadata. Use distinctive keys. |
| `allowed-tools` | Optional / experimental | A space-separated list of pre-approved tools. Host support and exact semantics vary. |

Source: [Agent Skills frontmatter specification](https://agentskills.io/specification#frontmatter).

### Portable authoring recommendations

The specification imposes no body-section format, but recommends procedural instructions, input/output examples, and edge cases. It also defines the progressive-disclosure model: metadata is available at startup, full `SKILL.md` loads after activation, and supporting files load only when needed. Keep the full instructions below roughly 5,000 tokens and `SKILL.md` under 500 lines; move deep details to focused support files. [Progressive disclosure](https://agentskills.io/specification#progressive-disclosure).

Use relative paths from the skill root when linking support material and avoid deep chains of references. The specification recommends the `skills-ref validate ./my-skill` validator. [File references and validation](https://agentskills.io/specification#file-references).

The description is the primary activation signal. It should lead with the user goal and trigger contexts, cover realistic synonymous requests, and be specific enough to exclude nearby-but-different tasks. The Agent Skills authoring guide recommends a labeled set of positive and near-miss negative trigger queries, repeated runs to measure nondeterministic activation, and a held-out validation split when refining descriptions. [Optimizing descriptions](https://agentskills.io/skill-creation/optimizing-descriptions).

## 2. OpenAI Codex and ChatGPT

### What conforms to the portable standard

OpenAI describes a skill as a directory containing `SKILL.md` plus optional scripts and references, with `name` and `description` required in `SKILL.md`. It explicitly says its skills build on the open Agent Skills standard. [OpenAI Build skills](https://learn.chatgpt.com/docs/build-skills.md).

Codex uses progressive disclosure: it initially receives each skill's name, description, and path, then loads the full instructions when selected. The initial catalog uses at most 2% of the model context window (or 8,000 characters if unknown), shortening descriptions before omitting skills. Therefore, descriptions should be concise, front-load the use case and trigger terms, and state clear boundaries. [OpenAI Build skills: usage and activation](https://learn.chatgpt.com/docs/build-skills.md).

OpenAI's recommended workflow shape is directly compatible with the portable profile:

- keep one recognizable user goal per skill;
- prefer instructions over scripts unless deterministic computation or external tooling is necessary;
- use imperative steps and state explicit inputs and outputs;
- put detailed policies, schemas, examples, and background in `references/`; templates in `assets/`; deterministic processing in `scripts/`;
- test direct, indirect, incomplete, non-matching, and edge-case requests.

Sources: [OpenAI Build skills for plugins](https://developers.openai.com/plugins/build/skills) and [Skills concept](https://developers.openai.com/plugins/concepts/skills).

### Codex-specific extensions (not portable format)

| Extension | Codex behavior | Portability treatment |
| --- | --- | --- |
| Discovery hierarchy | Repository `.agents/skills` from CWD upward to repository root; user `$HOME/.agents/skills`; admin `/etc/codex/skills`; OpenAI system skills. Symlink targets are followed. | Use when targeting local Codex only; it does not alter a portable skill's contents. |
| Explicit invocation | Codex CLI/IDE supports `$skill-name`; `/skills` exposes available skills. | Host UI behavior, not a `SKILL.md` rule. |
| `agents/openai.yaml` | Optional UI metadata, `policy.allow_implicit_invocation`, and tool/MCP dependency declarations. | Keep out of portable frontmatter. Add only when packaging for OpenAI surfaces. |
| Plugin packaging/distribution | A plugin may package skills alone or with MCP configuration and apps. | Distribution mechanism; retain an independently valid `SKILL.md`. |

The documented `agents/openai.yaml` policy can set `allow_implicit_invocation: false`; dependencies can declare MCP tools. This is an integration file beside the skill rather than Agent Skills frontmatter. [OpenAI Build skills: optional metadata](https://learn.chatgpt.com/docs/build-skills.md).

## 3. Anthropic Claude Code

Claude Code says it follows the Agent Skills open standard and extends it with invocation controls, subagent execution, and dynamic context injection. [Claude Code skills overview](https://docs.anthropic.com/en/docs/claude-code/slash-commands). The portable standard is therefore valid for Claude Code, but Claude Code's local loader is more permissive than portable validators.

### Claude Code local discovery and lifecycle

Claude Code loads local skills from `~/.claude/skills/<skill-name>/SKILL.md`, `.claude/skills/<skill-name>/SKILL.md`, plugin `skills/<skill-name>/SKILL.md`, and enterprise-managed locations. It discovers parent project skill directories up to the repository root; nested skill directories activate when Claude touches their subtree. It watches existing directories for `SKILL.md` changes during the session. [Where skills live](https://docs.anthropic.com/en/docs/claude-code/slash-commands#where-skills-live).

For local Claude Code skills, `name` is optional (the directory name supplies a command name) and `description` is recommended (otherwise Claude uses the first Markdown paragraph). That permissiveness does **not** weaken the portable baseline: a cross-host skill should still provide both required Agent Skills fields and make `name` match its directory.

Once a Claude Code skill is invoked, its rendered body remains in context across turns. The documentation therefore recommends concise instruction bodies, matching the portable progressive-disclosure advice. [Skill content lifecycle](https://docs.anthropic.com/en/docs/claude-code/slash-commands#skill-content-lifecycle).

### Claude Code-only frontmatter

The following are local Claude Code extensions and must not be inserted into a portable upload/package profile: `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `disallowed-tools`, `model`, `effort`, `context`, `agent`, `background`, `hooks`, `paths`, and `shell`. [Claude Code frontmatter reference](https://docs.anthropic.com/en/docs/claude-code/slash-commands#frontmatter-reference).

Important examples:

- `disable-model-invocation: true` permits only explicit user invocation; use it for a side-effecting task that should not run implicitly.
- `user-invocable: false` makes a skill model-only; use it for passive reference knowledge rather than a user command.
- `context: fork` runs an explicit task in a forked subagent context; `agent` and `background` tune that run.
- `allowed-tools` grants no-prompt access for the active invocation turn; `disallowed-tools` temporarily removes tools.
- A line such as `` !`command` `` performs Claude Code dynamic context injection, running the command and inlining its output before Claude sees the skill.

These mechanisms are powerful but change control, permission, and runtime semantics; they should be introduced only for Claude Code-targeted skills after a host-specific security review. [Invocation control](https://docs.anthropic.com/en/docs/claude-code/slash-commands#control-who-invokes-a-skill) and [subagent execution](https://docs.anthropic.com/en/docs/claude-code/slash-commands#run-skills-in-a-subagent).

### Critical Anthropic portability boundary

Anthropic documents a hard packaging/API boundary: outside local Claude Code, only the Agent Skills fields are accepted—`name`, `description`, `license`, `compatibility`, `metadata`, and `allowed-tools`. Claude.ai uploads, the Skills API, and `package_skill.py` reject non-standard fields rather than ignoring them. Claude Code-only body capabilities, including dynamic context injection, do not work in Claude.ai chat or through the Skills API. [Using skill frontmatter outside Claude Code](https://docs.anthropic.com/en/docs/claude-code/slash-commands#using-skill-frontmatter-outside-claude-code).

## 4. Portable versus platform-specific: decision table

| Concern | Portable Agent Skills | OpenAI Codex / ChatGPT | Claude Code local |
| --- | --- | --- | --- |
| Entrypoint | `SKILL.md` required | Same | Same |
| Required metadata | `name`, `description` | Same | More permissive locally, but standard fields remain cross-host baseline |
| Standard optional metadata | `license`, `compatibility`, `metadata`, experimental `allowed-tools` | Supported standard profile; may add sidecar file | Supported standard profile |
| Description semantics | What it does + when to use it | Implicit selection; description may be shortened in a bounded catalog | Automatic selection, plus `when_to_use` extension |
| Resources | Relative `scripts/`, `references/`, `assets/` recommended | Same role and layout recommended | Same role and layout recommended |
| Discovery paths | Not standardized | `.agents/skills` hierarchy | `.claude/skills` hierarchy |
| Invocation policy | Not standardized | `agents/openai.yaml` policy | `disable-model-invocation`, `user-invocable`, and settings |
| Tool/MCP declarations | `allowed-tools` is experimental only | `agents/openai.yaml` dependencies | `allowed-tools`/`disallowed-tools` local permission behavior |
| Dynamic shell injection | Not standardized | Not described as a core skill format feature | `` !`command` `` extension only |
| Subagent execution | Not standardized | Product/runtime feature outside portable frontmatter | `context: fork`, `agent`, `background` extensions |

## 5. Actionable recommendations for this repository

The repository currently uses root-level skill directories with `SKILL.md` entrypoints. Preserve that organization if it is the local TraeX/other-host discovery contract, but publish and validate every core `SKILL.md` as a portable Agent Skills unit. Do not infer current platform support merely from this report; verify the target host's discovery path at installation time.

1. **Adopt the strict portable frontmatter baseline for all distributable skills.** Require a `name` that exactly matches its directory and uses `a-z`, `0-9`, and single hyphens; require a non-empty, <=1024-character `description`; allow only standard optional fields in the core file. This is stricter than local Claude Code but prevents later Claude.ai/API packaging failures.

2. **Treat the description as production metadata.** Rewrite descriptions to start with the user goal, list realistic trigger phrases/synonyms, and state an adjacent-task boundary. Avoid implementation-first wording. Build a small positive and near-miss negative trigger corpus for each major skill; run it against each supported host where observability is available.

3. **Keep `SKILL.md` an activation-and-routing document.** Aim for <500 lines and <5,000 instruction tokens. Put detailed schemas, long examples, provider-specific manuals, and extensive checklists in focused `references/`; place copyable templates in `assets/`; reserve `scripts/` for deterministic work or external tooling. Every support file needs an explicit, shallow relative link from `SKILL.md` that says when to load/run it.

4. **Make workflow boundaries operational.** Each body should identify required input, ordered steps, expected output, what must not be inferred, and clarification/stop conditions. This addresses overlap among the repository's short-drama and prompt-generation skills without relying only on trigger keywords.

5. **Separate platform integration from portable skills.** For Codex packaging, add `agents/openai.yaml` only where OpenAI UI metadata, implicit-invocation policy, or MCP dependencies are actually needed. For Claude Code-only features (argument expansion, `context: fork`, dynamic shell injection, hooks, model overrides), keep a dedicated Claude-specific distribution layer or document that the skill is local-Claude-only. Never place those fields in the standard profile intended for Claude.ai/API packaging.

6. **Be conservative with tool permissions.** Omit `allowed-tools` unless a host-specific benefit is proven; the portable field is experimental and semantics differ. If a Claude Code skill needs `allowed-tools`, use the narrowest patterns and document why, because local permissions can be granted for the invocation turn. Do not use broad dynamic shell injection in portable skills.

7. **Add two validation gates before distribution.** First run a standard-format validator such as `skills-ref validate <skill-dir>` for the portable contract. Then run each target platform's local validator/discovery test. The two gates detect different failures: schema/portability versus host discovery/integration.

### Recommended portable starter template

```md
---
name: kebab-case-directory-matching-name
description: Use when the user wants to [user goal], including [natural trigger phrases]. Do not use for [adjacent workflow]; use [other route] instead.
license: MIT # optional
compatibility: Requires git and jq # optional, only when true
metadata: # optional string-to-string map
  author: example-org
allowed-tools: Read Grep # optional; experimental and host-dependent
---

# Skill title

## Scope and inputs

State the required inputs and any prerequisites.

## Workflow

1. Perform the first deterministic step.
2. Load [targeted reference](references/reference.md) only when its condition applies.
3. Stop and ask for a decision when the stated boundary is reached.

## Output contract

State the expected artifact, key fields, and completion checks.
```

## Adoption checklist

- [ ] Directory name and `name` conform to the portable naming rule and match exactly.
- [ ] `description` is non-empty, <=1024 characters, goal-first, trigger-aware, and bounded.
- [ ] Core frontmatter contains no host-only keys.
- [ ] Full `SKILL.md` is concise; support content is explicit and shallowly referenced.
- [ ] Deterministic scripts document dependencies, failures, and edge cases.
- [ ] Positive and near-miss activation tests exist for the skill's description.
- [ ] Portable validation and each intended host's discovery test both pass.
- [ ] Any Codex or Claude Code extension is in a clearly labeled platform integration layer.
