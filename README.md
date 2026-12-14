# Momo Knew That! companion files (v1.2)
- notebooks/ch00..ch66.ipynb : each chapter's code cells, numbered as in the book. Run top to bottom.
- projects/rag_assistant : full RAG pipeline (CPU, SmolLM2-1.7B). `python rag.py`
- projects/deploy        : FastAPI service + tests + Dockerfile + CI. See its README.
- projects/mcp_demo      : real MCP server and client. `python client.py`
- requirements.txt / requirements-extras.txt : tested versions.
- TEST_REPORT.md, CHANGELOG.md : what was run, what was not.
No secrets are included. Optional API examples need your own key.

## Open in Colab (one click)

Notebook numbers match the chapter numbers printed in the book.

| Chapter | Title | Notebook |
|---|---|---|
| 0 | Welcome to the Academy | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch00.ipynb) |
| 1 | What Is Machine Learning? | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch01.ipynb) |
| 2 | Python & Data | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch02.ipynb) |
| 3 | Python from Zero | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch03.ipynb) |
| 4 | NumPy Superpowers | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch04.ipynb) |
| 5 | Data Wrangling and EDA | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch05.ipynb) |
| 6 | Vectors and Matrices | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch06.ipynb) |
| 7 | Probability and Statistics | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch07.ipynb) |
| 8 | Calculus and Optimization | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch08.ipynb) |
| 9 | Predicting Numbers | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch09.ipynb) |
| 10 | How Machines Learn | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch10.ipynb) |
| 11 | Sorting Things | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch11.ipynb) |
| 12 | Judging Models | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch12.ipynb) |
| 13 | Train, Validation and Test | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch13.ipynb) |
| 14 | Messy Real Data | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch14.ipynb) |
| 15 | Regularized and Polynomial Regression | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch15.ipynb) |
| 16 | SVM and Naive Bayes | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch16.ipynb) |
| 17 | Boosting and Tabular Pros | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch17.ipynb) |
| 18 | Metrics That Matter | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch18.ipynb) |
| 19 | Explain and Trust | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch19.ipynb) |
| 20 | Elastic Net, Gaussian Processes and Bayesian Thinking | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch20.ipynb) |
| 21 | Causal Inference: Correlation Is Not Cause | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch21.ipynb) |
| 22 | Finding Patterns | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch22.ipynb) |
| 23 | More Unsupervised Learning | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch23.ipynb) |
| 24 | Time Series | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch24.ipynb) |
| 25 | Recommenders | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch25.ipynb) |
| 26 | Learning When the World Changes | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch26.ipynb) |
| 27 | Neural Networks | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch27.ipynb) |
| 28 | Neurons from Scratch | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch28.ipynb) |
| 29 | Backprop by Hand | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch29.ipynb) |
| 30 | PyTorch Training Fundamentals | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch30.ipynb) |
| 31 | Teaching Machines to See | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch31.ipynb) |
| 32 | CNN Architectures | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch32.ipynb) |
| 33 | Detection, Segmentation and Vision-Language | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch33.ipynb) |
| 34 | Remembering Sequences | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch34.ipynb) |
| 35 | Squeeze, Sample, Forge | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch35.ipynb) |
| 36 | Graphs: Who Knows Whom | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch36.ipynb) |
| 37 | Learning by Trying | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch37.ipynb) |
| 38 | Deep Reinforcement Learning by Hand | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch38.ipynb) |
| 39 | Self-Supervised Learning | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch39.ipynb) |
| 40 | Machines That Read | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch40.ipynb) |
| 41 | Tokens and Embeddings | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch41.ipynb) |
| 42 | Attention from Scratch | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch42.ipynb) |
| 43 | The Transformer and a Mini-GPT | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch43.ipynb) |
| 44 | Large Language Models | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch44.ipynb) |
| 45 | How LLMs Are Trained | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch45.ipynb) |
| 46 | Train a Tiny Language Model for Real | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch46.ipynb) |
| 47 | Making LLMs Efficient | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch47.ipynb) |
| 48 | Distill, Merge and Scale Out | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch48.ipynb) |
| 49 | Running LLMs | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch49.ipynb) |
| 50 | Agents & Tools | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch50.ipynb) |
| 51 | RAG and Vector Search | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch51.ipynb) |
| 52 | Advanced Retrieval and Context Engineering | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch52.ipynb) |
| 53 | Tool Calling and Real Agents | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch53.ipynb) |
| 54 | MCP, A2A and Multi-Agent Systems | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch54.ipynb) |
| 55 | A2A: Agents Talking to Agents for Real | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch55.ipynb) |
| 56 | Making Pictures & Sound | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch56.ipynb) |
| 57 | Diffusion and Flow Matching Deep Dive | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch57.ipynb) |
| 58 | Images, Video, Audio and 3D | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch58.ipynb) |
| 59 | World Models and Robotics | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch59.ipynb) |
| 60 | Ship It Responsibly | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch60.ipynb) |
| 61 | Deployment and MLOps | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch61.ipynb) |
| 62 | Real Projects: A Vector Database and Experiment Tracking | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch62.ipynb) |
| 63 | LLMOps, Evals and Monitoring | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch63.ipynb) |
| 64 | AI Security, Fairness and Governance | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch64.ipynb) |
| 65 | Capstone: Ship Your Own ML Project | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch65.ipynb) |
| 66 | What's Next? | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ShawnLRH/momo-knew-that-ml/blob/main/notebooks/ch66.ipynb) |
