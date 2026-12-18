"""Exercise observable CLI behavior with isolated articles, never repository edits."""

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'check_article.py'


class ArticleCheckTests(unittest.TestCase):
    def run_check(self, files, names=('article.md',)):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name, text in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding='utf-8')
            before = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
                      for p in root.rglob('*') if p.is_file()}
            result = subprocess.run([sys.executable, str(SCRIPT), '--root', str(root), '--json', *names],
                                    capture_output=True, text=True, check=False)
            after = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
                     for p in root.rglob('*') if p.is_file()}
            self.assertEqual(before, after, '检查器必须保持所有文件不变')
            return result.returncode, json.loads(result.stdout)

    def test_complete_article_with_code_repeated_anchors_and_assets(self):
        article = '''---
title: 示例
---
# 文题

[第一次](#1-概念) · [第二次](#1-概念-1)
[附件](<assets/diagram (v1).svg>) · [引用式][manual]

## 1. 概念

句子。[^source]
`[伪链接](missing.md)`
<!-- [不显示](missing.md) -->

```markdown
# 不是第二文题
[代码示例](absent.md)
[^undefined]
```

## 1. 概念

[^source]: [依据](https://example.invalid/not-checked)
[manual]: other.md#实践
'''
        code, report = self.run_check({'article.md': article,
                                      'other.md': '# 手册\n\n## 实践\n',
                                      'assets/diagram (v1).svg': '<svg/>'})
        self.assertEqual(code, 0)
        self.assertEqual(report['errors'], 0)
        self.assertGreater(report['warnings'], 0)  # Repeated section numbers need editorial review.

    def test_finds_real_breaks_in_two_files(self):
        code, report = self.run_check({
            'article.md': '# 文题\n\n# 另一个文题\n\n[^lost]\n\n[坏链接](missing.md)\n[坏锚点](other.md#不存在)\n[引用][missing]\n',
            'other.md': '手册\n====\n\n[^x]: 一\n[^x]: 二\n'}, ('article.md', 'other.md'))
        self.assertEqual(code, 1)
        codes = {item['code'] for item in report['findings']}
        self.assertTrue({'TITLE_COUNT', 'FOOTNOTE_MISSING', 'FOOTNOTE_DUPLICATE',
                         'LOCAL_LINK_MISSING', 'ANCHOR_MISSING', 'REFERENCE_MISSING'} <= codes)
        self.assertEqual(report['files_checked'], 2)

    def test_unclosed_code_is_not_a_success(self):
        code, report = self.run_check({'article.md': '# 文题\n\n```python\nprint(1)\n'})
        self.assertEqual(code, 1)
        issue = next(f for f in report['findings'] if f['code'] == 'UNCLOSED_FENCE')
        self.assertEqual(issue['line'], 3)

    def test_relative_link_cannot_read_outside_root(self):
        code, report = self.run_check({'article.md': '# 文题\n\n[外部](../outside.md)\n'})
        self.assertEqual(code, 1)
        self.assertEqual(report['findings'][0]['code'], 'OUTSIDE_ROOT')

    def test_invalid_input_has_distinct_exit_code(self):
        code, report = self.run_check({'article.md': '# 文题\n'}, ('missing.md',))
        self.assertEqual(code, 2)
        self.assertEqual(report['status'], 'input_error')

    def test_nested_parentheses_and_percent_encoded_paths(self):
        code, report = self.run_check({
            'article.md': '# 文题\n\n[括号路径](assets/a(b).svg)\n[空格](other%20file.md#标题)\n',
            'assets/a(b).svg': '<svg/>', 'other file.md': '# 标题\n'})
        self.assertEqual(code, 0)
        self.assertEqual(report['findings'], [])

    def test_adjacent_footnotes_and_comment_syntax_inside_code(self):
        code, report = self.run_check({'article.md': '''# 文题

正文。[^one][^two]

```html
<!-- 这是代码中的未闭合注释，不影响 Markdown
```

## C#

[章节](#c)
[^one]: 第一项
[^two]: 第二项
'''})
        self.assertEqual(code, 0)
        self.assertEqual(report['findings'], [])


if __name__ == '__main__':
    unittest.main()
