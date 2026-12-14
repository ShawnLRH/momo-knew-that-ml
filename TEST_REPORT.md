# Test report, v1.2 (14 Dec 2026)
Platform: Windows 11, CPU for everything except the four GPU items (Colab T4, 14 Dec 2026).
Environments: Python 3.14.4 (core notebooks) and Python 3.11 (extras). Versions are in requirements*.txt.

## Links
- Repository (public): https://github.com/ShawnLRH/momo-knew-that-ml
- Notebooks, one-click Colab badges for all 67: https://github.com/ShawnLRH/momo-knew-that-ml#open-in-colab-one-click
- Colab URL pattern: https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch01.ipynb
- Projects: .../tree/main/projects (deploy, rag_assistant, mcp_demo). Changelog: .../blob/main/CHANGELOG.md
- Checked: the repo serves ch01.ipynb and the README with all 67 Colab links. The Colab pages themselves were NOT opened,
  and no notebook was run from a Colab link.

## Passed
- All 67 chapter notebooks (0-66, numbered as printed in the book): every code cell ran with 0 failures (author's own environment, not a separate
  clean machine). Chapters 0-15 and 57 plus parts A-H were re-run for v1.2. Outputs in the book come from these runs.
- New in v1.2 (chapters 20, 21, 26, 39, 38, 46, 48, 62 and 55): all cells ran, fixed seeds, about 20-35 s per chapter group. Every number in the text
  was taken from printed output. Reported results include the unflattering ones (e.g. the masked-pixel autoencoder in
  Ch39 scored slightly below raw pixels; small replay buffers barely helped in Ch26).
- projects/deploy: `pytest` 4 passed. A live `uvicorn` run answered /ready and /predict. Docker build NOT run.
- projects/rag_assistant: real LLM answers with citations, refuses with no evidence, 3 asserts passed (CPU, SmolLM2-1.7B).
- projects/mcp_demo: real stdio MCP client + server (discovery, call, unknown tool, bad argument), SDK 2.3.
- Bonus snippets on CPU (Python 3.11): c101 c111 c123 x22 x25 x27 x35 x45 x47_c1-c4 x49_c1 x49_c2 x53_c1-c3 x54,
  and new: x65_c1-c3 (Chroma, MLflow with a local SQLite file), x66_c1-c6 (A2A-style FastAPI/httpx system run in-process).
- Bonus snippets on Colab T4: Gemma 4 E2B (c121), QLoRA setup (x44_c), SDXL Turbo (c141, x51_c1).
  c141 and x51_c1 must run after a session restart (earlier models keep GPU memory and cause OOM).
- Layout: automatic overlap/overflow check 0 problems on all 708 pages; embedded fonts verified; 83 PDF bookmarks.
  I viewed a sample of pages at full resolution, not every page.

## NOT tested
- x48_c1 (Anthropic API tool loop): needs an API key. Follows the documented flow but never ran.
- x64_c1 (chapter 48, CUDA event timing) and x64_c2 (Triton kernel): syntax-checked only, no GPU/Triton here.
- x33_c1 (bf16, CUDA), x34_c1 (ResNet transfer on GPU), x28_c1 (UMAP, timed out on CPU), c73 (TabPFN: needs Prior Labs login).
- GitHub Actions workflow and Dockerfile: written, never executed.
- Ch55 is A2A-style, not byte-for-byte compliant with the official protocol. Check the official A2A docs.
- Ch26 federated demo uses an IID split only. Ch38 SAC, EWC, CQL/IQL are explained or named only, not implemented.
- Model appendix: snapshot of 14 Dec 2026 from official pages where opened. Press-only facts are marked "reported".
  Benchmark scores are deliberately not listed. Dates for several items could not be confirmed.
- No independent audit and no fresh-machine run. Numbers may vary slightly by library version and seed.
