# Test report, v1.1 (14 Dec 2026)
Platform: Windows 11, CPU for everything except the four GPU items (Colab T4, 14 Dec 2026).
Environments: Python 3.14.4 (core notebooks) and Python 3.11 (extras). Versions are in requirements*.txt.

## Passed
- All 58 chapter notebooks: every code cell ran with 0 failures (run in the author's own environment,
  not a separate clean machine). Outputs shown in the book come from these runs.
- projects/deploy: `pytest` 4 passed (live/ready, valid + repeatable prediction, bad input 422, not-ready 503).
  A live `uvicorn` run answered /ready and /predict over HTTP. Docker build NOT run.
- projects/rag_assistant: `python rag.py` real LLM answers with citations, refuses with no evidence,
  3 asserts passed (CPU, SmolLM2-1.7B-Instruct).
- projects/mcp_demo: real stdio MCP client + server (discovery, call, unknown tool error, bad argument error), SDK 2.3.
- Bonus snippets on CPU: c101 c111 c123 x22 x25 x27 x35 x45 x47_c1 x49_c1 x53_c2 x54.
- Bonus snippets on Colab T4: Gemma 4 E2B (c121), QLoRA setup (x44_c), SDXL Turbo (c141, x51_c1).
  c141 and x51_c1 must run after a session restart (the earlier models keep GPU memory and cause OOM).

## NOT tested
- x48_c1 (Anthropic API tool loop): needs an API key. The code follows the documented message flow but never ran.
- x33_c1 (bf16, needs CUDA), x34_c1 (ResNet transfer on GPU), x28_c1 (UMAP, timed out on CPU), c73 (TabPFN: needs Prior Labs login).
- GitHub Actions workflow and Dockerfile: written, never executed.
- No independent audit and no fresh-machine run. Numbers may vary slightly by library version and seed.
