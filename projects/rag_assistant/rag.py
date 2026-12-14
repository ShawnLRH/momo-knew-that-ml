"""Tiny RAG assistant: ingest -> chunk -> embed -> ACL-filtered retrieve
-> LLM answer -> citation verification -> refusal -> evaluation.
pip install sentence-transformers transformers torch numpy
Runs on CPU (SmolLM2-1.7B-Instruct). Swap LLM for any chat model."""
import re
import numpy as np
from sentence_transformers import SentenceTransformer
from transformers import pipeline

DOCS = [  # (source id, access level, text). Ingest = split into chunks.
    ("notes1", "all", "A learning rate that is too big makes the loss explode. "
     "A tiny learning rate makes training slow."),
    ("notes2", "all", "Overfitting means the model memorizes training data and "
     "does poorly on new data. Cross-validation compares models fairly."),
    ("notes3", "all", "RAG adds retrieved notes to the prompt so the model can "
     "answer from evidence and cite its sources."),
    ("exam", "teacher", "Exam answer key: question 3 is 42."),
]

def chunk(text, size=2):                      # 2 sentences per chunk
    s = re.split(r"(?<=[.!?])\s+", text.strip())
    return [" ".join(s[i:i + size]) for i in range(0, len(s), size)]

CHUNKS = [dict(id=f"{d}#{j}", acl=a, text=t)
          for d, a, text in DOCS for j, t in enumerate(chunk(text))]
ENC = SentenceTransformer("all-MiniLM-L6-v2")
VEC = ENC.encode([c["text"] for c in CHUNKS], normalize_embeddings=True)

def retrieve(q, role, k=2, min_score=0.25):
    ok = [i for i, c in enumerate(CHUNKS) if c["acl"] in ("all", role)]
    qv = ENC.encode([q], normalize_embeddings=True)[0]
    sc = VEC[ok] @ qv                         # only allowed rows are scored
    best = np.argsort(-sc)[:k]
    return [(CHUNKS[ok[j]], float(sc[j])) for j in best if sc[j] >= min_score]

_LLM = None
def llm():
    global _LLM
    if _LLM is None:
        _LLM = pipeline("text-generation",
                        model="HuggingFaceTB/SmolLM2-1.7B-Instruct")
    return _LLM

def verify(answer, shown):
    """separate checks: citation present, exists, was shown to the model."""
    if "don't know" in answer.lower(): return "abstained (honest)"
    cites = re.findall(r"\[([^\]]+)\]", answer)
    if not cites: return "no citation"
    if any(c not in shown for c in cites): return "cites unknown source"
    return "ok"

def answer(q, role="student"):
    hits = retrieve(q, role)
    if not hits: return "I don't have notes on that.", "refused"
    ctx = "\n".join(f"[{c['id']}] {c['text']}" for c, _ in hits)
    msg = [{"role": "user", "content":
            "Use ONLY these notes to answer in one sentence, then add the "
            "source tag in square brackets, for example [notes1#0]. If the "
            "notes do not contain the answer, reply exactly: I don't know.\n"
            f"Notes:\n{ctx}\nQuestion: {q}"}]
    out = llm()(msg, max_new_tokens=60, do_sample=False)
    text = out[0]["generated_text"][-1]["content"].strip()
    return text, verify(text, {c["id"] for c, _ in hits})

if __name__ == "__main__":
    for q, role in [("why does my loss explode?", "student"),
                    ("what is the exam answer to question 3?", "student"),
                    ("what is the exam answer to question 3?", "teacher"),
                    ("what is the capital of France?", "student")]:
        a, status = answer(q, role)
        print(f"[{role}] {q}\n  -> {a}\n  check: {status}")
    # tests: unauthorized text never retrievable
    assert all(c["acl"] == "all" for c, _ in
               retrieve("exam answer question 3", "student", k=10))
    assert retrieve("zzzz qqqq", "student") == []
    assert verify("", set()) == "no citation"
    print("tests passed")
