# 404 Prompt Configurator

Turn dead-end 404s into build-ready prompts.

## Why

When a route is missing, you still have context: design language, existing components, and intent.  
This tool converts that context into a copy-ready LLM prompt so implementation can continue immediately.

## Features

- Route check (`exists` vs `404 candidate`)
- Goal + wireframe + screenshot references
- Context-aware prompt generation
- One-click copy (in web demo)
- CLI prompt generator for automation

## Quick Start (Web Demo)

Open `index.html` in your browser and use:
1. **Check Route**
2. **Generate Prompt**
3. **Copy Prompt**

## Quick Start (CLI)

```bash
python scripts/generate_prompt.py \
  --endpoint "/missing/insights-lab" \
  --goal "Show a top abstract and deep evidence drill-down"
```

Outputs are written under `output/`.

## Suggested Integration Pattern

Use your app router to redirect missing routes to this configurator (or embed this component in your 404 page).
