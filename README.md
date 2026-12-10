# Dataset Class Imbalance Reporter

**GOVIND AI LABS — Govind Singh Kushwah**

Summarize class frequencies, minority support and imbalance ratios from fictional machine-learning dataset counts.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Fictional data only. Aggregate class counts only; zero-count classes retained. Imbalance ratio is undefined when minimum support is zero. No demographic analysis or model training.

## Research Context and Attribution

- [jijunhao/SyntheticResumeData](https://github.com/jijunhao/SyntheticResumeData) — previously reported license metadata: Apache-2.0; research reference only.
- [florex/resume_corpus](https://github.com/florex/resume_corpus) — previously reported license metadata: unknown; research reference only.
- [fairlearn/fairlearn](https://github.com/fairlearn/fairlearn) — previously reported license metadata: MIT; research reference only.

Independently written with AI assistance; no upstream source, data, models or assets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

9 local tests passed, including CLI demo and malformed input. See TEST_REPORT.txt. GitHub CI configured, not remotely verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
