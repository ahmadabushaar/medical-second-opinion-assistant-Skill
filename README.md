# Medical Second Opinion Assistant

A structured medical second opinion that makes you an informed patient: differentials, tests, treatment options and health-insurance rights. Never replaces a doctor.

![license](https://img.shields.io/badge/license-MIT-green) ![language](https://img.shields.io/badge/language-AR-orange) ![format](https://img.shields.io/badge/format-Agent%20Skill%20(SKILL.md)-blue) ![secrets](https://img.shields.io/badge/secrets-gitleaks%20scanned-brightgreen)

> **Not medical advice.** This skill helps you understand and prepare. Diagnosis and treatment belong to your doctor. In an emergency call 112 (EU) or your local number.

## What this is

An **Agent Skill**: a `SKILL.md` file with instructions, plus helper files (`references/`, `scripts/`, `assets/`). It follows the open [Agent Skills](https://agentskills.io) format, so it works with any AI agent or LLM, not one vendor. The agent loads it only when your request matches. The skill's instructions are written in Arabic; the agent answers in your language.

## Features

- Screens for emergencies (red flags) first, every time.
- Takes a structured history, then reasons through differentials like a medical board (several specialist viewpoints).
- Explains lab results, imaging reports and medication questions, including interactions.
- Tells you which tests to ask for, your treatment options and your rights as a patient with your health insurer.

## Example prompts

Just ask in plain language, in any language. For example:

> I've had chest pain on and off for a week, what could it be?

> Explain my blood test results: ...

> Is it safe to take ibuprofen with my blood pressure medication?

> My doctor suggested surgery, what questions should I ask?

## What you get

A structured answer: urgency, likely explanations, what to ask your doctor, and next steps.

## Install

**Any coding agent** (Claude Code, OpenAI Codex, Gemini CLI, Cursor, GitHub Copilot, Windsurf and more), one command:

```bash
npx skills add ahmadabushaar/medical-second-opinion-assistant-Skill
```

**Manually:** clone this repo into your agent's skills folder, for example:

```bash
git clone https://github.com/ahmadabushaar/medical-second-opinion-assistant-Skill.git ~/.claude/skills/hospital   # Claude Code
git clone https://github.com/ahmadabushaar/medical-second-opinion-assistant-Skill.git .agents/skills/hospital     # Codex and other agents (project folder)
```

**Claude.ai / Claude Desktop:** download this repo as ZIP and upload it under *Settings → Capabilities → Skills*.

**Any chat LLM** (ChatGPT, Gemini, Mistral, local models): paste `SKILL.md` into the system prompt or custom instructions, and attach the files from `references/` when the instructions point to them.

## Before you run it

This skill includes scripts in `scripts/`. Read them before use, like any code you download. See [SECURITY.md](SECURITY.md).

## Works well with

- [medical-letter-assistant-Skill](https://github.com/ahmadabushaar/medical-letter-assistant-Skill)

## License

MIT. DICOM scripts and database-lookup references adapted from [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) (MIT), eval structure adapted from clinical-assistant (CC-BY-4.0). Details in `LICENSES/`.

<div dir="rtl">

## بالعربي

رأي طبي تاني منظّم: بتفحص علامات الخطر أول شي، وبتشرح التحاليل والأدوية والخيارات وحقوقك. ما بتغني عن الطبيب.

هاي سكل (Agent Skill) بتشتغل مع أي وكيل ذكاء اصطناعي أو أي LLM، مو بس Claude. ركّبها بأمر واحد: `npx skills add ahmadabushaar/medical-second-opinion-assistant-Skill`، أو انسخ محتوى `SKILL.md` كتعليمات للموديل اللي بتستعملو.

</div>

---

Made by [@ahmadabushaar](https://github.com/ahmadabushaar). More skills: see my profile.
