# examples

## 输入样例

`sample.docx` 是一份 3 段的 Word 文档（生成脚本：`make_sample.py`）：

| 段落 | 内容 | 考点 |
|---|---|---|
| 1 | `1.第一题：交付文档里写的部署步骤` | 行首半角序号 |
| 2 | `2. 第二题：正文里提到 31. 这个数字，不该被切开` | 正文里的 `31.` 不在行首，不切 |
| 3 | `3．第三题：全角句点也认` | 中文全角句点 |

## 期望输出

拆分后得到 3 个文件，正文见 `expected/*.txt`：

| 文件 | 正文 |
|---|---|
| `1.docx` | `1.第一题：交付文档里写的部署步骤` |
| `2.docx` | `2.第二题：正文里提到 31. 这个数字，不该被切开` |
| `3.docx` | `3.第三题：全角句点也认` |

注意 `2.docx` 的正文是连在一段里的：`31.` 没有被当成新切口。
（拆分时会去掉序号后的空格，输出统一成 `序号.正文` 的形式。）

## 一键跑

```bash
bash examples/run_example.sh
```

会拆到 `examples/output/`，再用 `verify_output.py` 对照 `expected/` 校验文件名和正文。
`examples/output/` 已被 gitignore。没有素材时也可以只重新生成输入样例：

```bash
python examples/make_sample.py
```
