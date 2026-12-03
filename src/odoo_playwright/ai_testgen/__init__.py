"""Ollama-driven test generation: tester declares cases, the model drafts, the tester approves,
the model writes the Playwright test and fixes it until pytest really passes.

    python -m odoo_playwright.ai_testgen draft --from brief.md --suite lien_he
    python -m odoo_playwright.ai_testgen build testcases/lien_he.md

See docs/ai-testgen.md.
"""
