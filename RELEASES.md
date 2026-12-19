# Releases

## 1.0.0

- Sim Hours run: `01a2904d-01fe-71c0-8e59-56f71a10ce6c`, order `larkspur-order-1` (new_product)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Stages passed the gate: check_allergen_swap, is_before_cutoff, requires_office_approval
- Left out by the gate (the app uses the model for these): check_spoiled_action
- Built at: 2026-12-19T21:57:06Z

## 1.1.0

- Sim Hours run: `01a2904d-01fe-71c0-8e59-56f71a10ce6c`, order `larkspur-change-1` (change)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Built at: 2026-12-19T22:14:26Z
- Note: Change order applied to the mold only; the tested helpers in app/rules.py are unchanged. model edits: R1, R2, R6
