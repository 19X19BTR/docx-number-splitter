#!/usr/bin/env bash
# 最小示例：拿 examples/sample.docx 跑一遍拆分，再对照 expected/ 校验输出。
set -euo pipefail

cd "$(dirname "$0")/.."

rm -rf examples/output
python3 split_doc.py --input examples/sample.docx --outdir examples/output
python3 examples/verify_output.py
