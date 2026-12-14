# v1.1 -> v1.2 change log
## Done
- Seven-part structure (I Academy, II Classical ML, III Deep Learning, IV Transformers and Foundation Models,
  V Generative and Agentic AI, VI Professional AI Engineering, VII Graduation) with part divider pages and a
  "How to read this book" page (four reading paths). Chapter numbers are fixed IDs; reading order differs.
- New chapters (numbers as printed): 39 Self-Supervised Learning; 20 Elastic Net, Gaussian Processes and Bayesian Thinking;
  21 Causal Inference; 26 Learning When the World Changes (active, online, continual, federated);
  38 Deep RL by Hand (REINFORCE, DQN, actor-critic, PPO, reward hacking, offline RL); 46 Train a Tiny
  Language Model for Real (SFT, DPO, RLVR/GRPO loops); 48 Distill, Merge and Scale Out;
  62 Vector Database and Experiment Tracking; 55 A2A-style agents talking to agents.
- Chapters are now numbered 0-66 in reading order (the seven parts), so the Contents and PDF bookmarks run in sequence.
- December 2026 model appendix grown to 12 pages (language, media, speech, robotics, OCR, tabular, benchmarks),
  each entry with an official link. Press-only facts are marked as such. Undisclosed sizes are never guessed.
- Notebooks for the nine new chapters added (renamed ch00-ch66 to match the printed numbers) (all executed, 0 failures). Extras pins: mlflow, chromadb, faiss-cpu.
## Not done / not tested
- Chapter 48 Colab snippets (CUDA timing, Triton) and Chapter 53 Anthropic tool loop were not run.
- Chapter 55 is A2A-style, not a byte-for-byte implementation of the official protocol.
- Docker image and GitHub Actions workflow in projects/deploy were not executed.
- No independent clean-machine run of every notebook yet.

# v1.0 -> v1.1 change log (against the 14 Dec 2026 revision brief)
## Done
- RAG: access filter now runs BEFORE ranking (Ch47); test tries every query as every role; citation checker
  separates empty / no citation / unknown source / overlap and no longer divides by zero. [content_D x47_5*]
- Complete RAG project with a real LLM, citation check and refusal (Ch47.6, projects/rag_assistant).
- Agent loop (Ch48): tool results go back into the message history, the model reads them, turn+time budget.
  Real per-tool timeout via a killable child process. Schema validator rejects non-object, bool-as-int, unknown/missing fields.
  Calculator has length, depth and size limits. API example is the full tool_result loop (not run: needs a key).
- Real MCP client/server (Ch49 bonus 2). A2A: NOT implemented (still explained/simulated).
- Standalone FastAPI app, liveness vs readiness, requirements, Dockerfile, tests, CI workflow (Ch53, projects/deploy).
- skops: independent allowlist, unexpected types rejected (Ch53 bonus).
- LLM eval (Ch54): numbers compared as numbers, whole words, negations rejected; adversarial cases with false-pass counts (contains: 4, careful: 0).
- Capstone feature ranges from training data only (Ch56).
- GRPO zero-variance handled, with an equal-rewards demo (Ch43).
- Early chapters: learned rules stored as numbers/questions/examples (p12); more GOOD examples (p15); self-supervised and
  semi-supervised added (p13); data not only tables (Ch2); PCA = retained variance (Ch8); temperature not safety (Ch12);
  JSON mode vs structured outputs (Ch13); TabPFN glossary entry.
- Ch1 quest solution added. Bibliography: 52 chapter-grouped sources with clickable links (7 pages). Clickable TOC, 65 PDF bookmarks.
## Not done (needs separate work)
- Seven-part reorganisation (Ch0-15 remain the Quick Start, Ch16+ the full curriculum) and reading paths.
- Model landscape appendix expansion to 8-12 pages with per-model official links.
- New topics: dedicated self-supervised chapter, Gaussian processes, Bayesian ML, causal inference, active/online/continual/federated
  learning, model merging, catastrophic forgetting; real SFT/DPO/RLVR/distillation training loops; DQN/PPO/SAC code; vector DB, experiment tracking projects.
- A2A real example, Docker/CI execution, one-click Colab links (notebooks are in the zip; the earlier request removed download links from the book).
- New diagrams (tensor shapes, attention maps) and extra manga variety.
