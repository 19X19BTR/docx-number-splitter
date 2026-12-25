#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""校验 examples/output/ 里的拆分结果是否符合 examples/expected/ 的期望。"""
import sys
from pathlib import Path

from docx import Document

HERE = Path(__file__).resolve().parent
EXPECTED = HERE / 'expected'
OUTPUT = HERE / 'output'


def main() -> int:
    failed = False
    expected_files = sorted(EXPECTED.glob('*.txt'), key=lambda p: int(p.stem))

    for txt in expected_files:
        name = txt.stem + '.docx'
        target = OUTPUT / name
        want = txt.read_text(encoding='utf-8').strip()
        if not target.exists():
            print(f'✗ 缺少 {name}')
            failed = True
            continue
        got = '\n'.join(p.text for p in Document(str(target)).paragraphs).strip()
        if got == want:
            print(f'✓ {name}  = {got}')
        else:
            print(f'✗ {name}  期望：{want!r}  实际：{got!r}')
            failed = True

    actual = sorted(p.name for p in OUTPUT.glob('*.docx')) if OUTPUT.exists() else []
    expected_names = [t.stem + '.docx' for t in expected_files]
    if actual != expected_names:
        print(f'✗ 输出文件列表不一致：期望 {expected_names}，实际 {actual}')
        failed = True

    print('全部符合期望 ✓' if not failed else '存在不符合项 ✗')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
