#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 examples/sample.docx —— 输入样例。

文档内容（3 段）：
  1.第一题：交付文档里写的部署步骤
  2. 第二题：正文里提到 31. 这个数字，不该被切开
  3．第三题：全角句点也认

期望输出：1.docx / 2.docx / 3.docx，正文见 examples/expected/*.txt
重新生成：python examples/make_sample.py
"""
from pathlib import Path

from docx import Document

PARAGRAPHS = [
    '1.第一题：交付文档里写的部署步骤',
    '2. 第二题：正文里提到 31. 这个数字，不该被切开',
    '3．第三题：全角句点也认',
]


def main():
    out = Path(__file__).resolve().parent / 'sample.docx'
    doc = Document()
    for text in PARAGRAPHS:
        doc.add_paragraph(text)
    doc.save(str(out))
    print(f'✓ 已生成输入样例：{out}')


if __name__ == '__main__':
    main()
