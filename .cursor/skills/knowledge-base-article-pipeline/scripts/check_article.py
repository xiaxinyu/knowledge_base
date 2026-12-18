#!/usr/bin/env python3
"""Read-only checks for common Markdown; no network or automatic repairs."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit


def visible_lines(text: str) -> tuple[list[str], int | None]:
    """Blank frontmatter, comments and fenced blocks while preserving line numbers."""
    lines = text.splitlines()
    result = []
    frontmatter = bool(lines and lines[0].strip() == '---')
    fence = None
    fence_line = None
    comment = False
    for number, line in enumerate(lines, 1):
        if frontmatter:
            if number > 1 and line.strip() in ('---', '...'):
                frontmatter = False
            result.append('')
            continue
        if fence:
            marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
                fence_line = None
            result.append('')
            continue
        # Comments can span lines or appear between visible fragments.
        parts = []
        while line:
            if comment:
                end = line.find('-->')
                if end < 0:
                    line = ''
                else:
                    line = line[end + 3:]
                    comment = False
            else:
                start = line.find('<!--')
                if start < 0:
                    parts.append(line)
                    line = ''
                else:
                    parts.append(line[:start])
                    line = line[start + 4:]
                    comment = True
        line = ''.join(parts)
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if marker:
            fence, fence_line = marker[1], number
            result.append('')
        else:
            result.append(line)
    return result, fence_line


def without_inline_code(line: str) -> str:
    return re.sub(r'(`+)(?!`)(.*?)\1(?!`)', '', line)


def slug(title: str) -> str:
    # Approximate GitHub rendered heading text for common Markdown syntax.
    title = re.sub(r'!?\[([^\]]+)\]\([^)]*\)', r'\1', title)
    title = re.sub(r'<[^>]+>', '', title)
    title = re.sub(r'(?<!\w)_([^_]+)_(?!\w)', r'\1', title)
    title = title.replace('*', '').replace('`', '').replace('~', '')
    title = html.unescape(title).strip().lower()
    return ''.join(c for c in title if c in '-_' or not unicodedata.category(c).startswith(('P', 'S'))).replace(' ', '-')


def headings(lines: list[str]) -> list[tuple[int, int, str]]:
    found = []
    for i, line in enumerate(lines):
        m = re.match(r'^ {0,3}(#{1,6})[ \t]+(.+?)\s*$', line)
        if m:
            found.append((i + 1, len(m[1]), re.sub(r'\s+#+$', '', m[2])))
        elif i and re.fullmatch(r' {0,3}(?:=+|-+)\s*', line) and lines[i - 1].strip():
            previous = lines[i - 1]
            if not re.match(r'^ {0,3}(?:#|>|[-+*] |\d+[.)] )', previous):
                found.append((i, 1 if line.strip().startswith('=') else 2, previous.strip()))
    return found


def anchors(lines: list[str]) -> set[str]:
    result = set()
    for _, _, title in headings(lines):
        base = slug(title)
        candidate, suffix = base, 0
        while candidate in result:
            suffix += 1
            candidate = f'{base}-{suffix}'
        result.add(candidate)
    for line in lines:
        result.update(re.findall(r'<(?:a|h[1-6])\b[^>]*\b(?:id|name)=["\']([^"\']+)["\']', line, re.I))
    return result


def inline_links(line: str):
    """Read ordinary inline destinations, including balanced parentheses."""
    for match in re.finditer(r'!?\[[^\]\n]*\]\(', line):
        start = match.end()
        depth = 1
        i = start
        escaped = False
        angle = False
        while i < len(line):
            char = line[i]
            if escaped:
                escaped = False
            elif char == '\\':
                escaped = True
            elif char == '<':
                angle = True
            elif char == '>':
                angle = False
            elif not angle and char == '(':
                depth += 1
            elif not angle and char == ')':
                depth -= 1
                if depth == 0:
                    body = line[start:i].strip()
                    if body.startswith('<') and '>' in body:
                        yield body[1:body.index('>')]
                    elif body:
                        yield re.split(r'\s+["\']', body, maxsplit=1)[0]
                    break
            i += 1


def normalize_ref(value: str) -> str:
    return ' '.join(value.split()).casefold()


def check(path: Path, root: Path) -> list[dict]:
    lines, unclosed = visible_lines(path.read_text(encoding='utf-8'))
    findings = []

    def add(severity, code, line, message):
        findings.append(dict(file=str(path.relative_to(root)), line=line, severity=severity, code=code, message=message))

    if unclosed:
        add('error', 'UNCLOSED_FENCE', unclosed, '围栏代码块未闭合，后续正文可能被隐藏')
    titles = [item for item in headings(lines) if item[1] == 1]
    if len(titles) != 1:
        add('error', 'TITLE_COUNT', titles[1][0] if len(titles) > 1 else 1, f'文章应有一个文题，检测到 {len(titles)} 个')
    numbers = [(n, int(m[1])) for n, level, title in headings(lines)
               if level == 2 and (m := re.match(r'^(\d+)\.\s', title))]
    counts = Counter(value for _, value in numbers)
    for n, value in numbers:
        if counts[value] > 1:
            add('warning', 'SECTION_DUPLICATE', n, f'二级章节号 {value} 重复，请核对体例')
    if numbers and [value for _, value in numbers] != list(range(1, len(numbers) + 1)):
        add('warning', 'SECTION_SEQUENCE', numbers[0][0], '编号二级章节未从 1 连续递增，请核对目录与体例')

    definitions, references, link_defs = {}, {}, {}
    for n, raw in enumerate(lines, 1):
        line = without_inline_code(raw)
        foot = re.match(r'^ {0,3}\[\^([^\]]+)\]:', line)
        if foot:
            if foot[1] in definitions:
                add('error', 'FOOTNOTE_DUPLICATE', n, f'脚注 {foot[1]} 重复定义')
            definitions[foot[1]] = n
            line = line[foot.end():]
        ref = re.match(r'^ {0,3}\[([^\]^]+)\]:\s*(<[^>]+>|\S+)', line)
        if ref:
            key = normalize_ref(ref[1])
            if key in link_defs:
                add('warning', 'REFERENCE_DUPLICATE', n, f'链接引用 {ref[1]} 重复定义')
            link_defs[key] = (ref[2].strip('<>'), n)
        for label in re.findall(r'\[\^([^\]]+)\]', line):
            references.setdefault(label, n)
    for label, n in references.items():
        if label not in definitions:
            add('error', 'FOOTNOTE_MISSING', n, f'脚注 {label} 缺少定义')
    for label, n in definitions.items():
        if label not in references:
            add('warning', 'FOOTNOTE_UNUSED', n, f'脚注 {label} 未被引用')

    cache = {path: anchors(lines)}

    def link(destination, n):
        destination = html.unescape(destination)
        parsed = urlsplit(destination)
        if parsed.scheme or parsed.netloc:
            return  # External URL reachability and evidence are deliberately not checked.
        if parsed.path.startswith('/'):
            add('warning', 'ABSOLUTE_LINK', n, f'根路径链接需确认渲染环境：{destination}')
            return
        target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
        if not target.is_relative_to(root):
            add('error', 'OUTSIDE_ROOT', n, f'相对链接越出仓库根：{destination}')
            return
        if not target.exists():
            add('error', 'LOCAL_LINK_MISSING', n, f'本地目标不存在：{destination}')
        elif parsed.fragment and target.suffix.lower() == '.md':
            if target not in cache:
                cache[target] = anchors(visible_lines(target.read_text(encoding='utf-8'))[0])
            if unquote(parsed.fragment) not in cache[target]:
                add('error', 'ANCHOR_MISSING', n, f'标题或显式锚点不存在：{destination}')

    for n, raw in enumerate(lines, 1):
        line = without_inline_code(raw)
        for destination in inline_links(line):
            link(destination, n)
        for m in re.finditer(r'!?\[([^\]\n]+)\]\[([^\]\n]*)\]', line):
            if m[1].startswith('^') or m[2].startswith('^'):
                continue  # Adjacent footnotes are not reference-style links.
            key = normalize_ref(m[2] or m[1])
            if key not in link_defs:
                add('error', 'REFERENCE_MISSING', n, f'链接引用 {m[2] or m[1]} 缺少定义')
    for destination, n in link_defs.values():
        link(destination, n)
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True, help='仓库根目录；文件参数相对此目录')
    parser.add_argument('--json', action='store_true', help='结构化输出；不会写文件')
    parser.add_argument('files', type=Path, nargs='+')
    args = parser.parse_args()
    root = args.root.resolve()
    findings = []
    try:
        if not root.is_dir():
            raise ValueError('仓库根目录不存在')
        for name in args.files:
            path = (root / name).resolve()
            if not path.is_relative_to(root) or not path.is_file() or path.suffix.lower() != '.md':
                raise ValueError(f'输入须为仓库根内的 Markdown 文件：{name}')
            findings.extend(check(path, root))
    except (OSError, UnicodeError, ValueError) as error:
        if args.json:
            print(json.dumps({'status': 'input_error', 'message': str(error)}, ensure_ascii=False))
        else:
            print(f'输入/执行失败：{error}', file=sys.stderr)
        return 2
    errors = sum(f['severity'] == 'error' for f in findings)
    warnings = len(findings) - errors
    if args.json:
        print(json.dumps({'files_checked': len(args.files), 'errors': errors, 'warnings': warnings,
                          'findings': findings, 'scope': 'local_markdown_only'}, ensure_ascii=False, indent=2))
    else:
        for f in findings:
            print(f"{f['file']}:{f['line']} [{f['severity']} {f['code']}] {f['message']}")
        print(f'本地 Markdown 检查：{len(args.files)} 文件，{errors} error，{warnings} warning；未核验事实或外部链接。')
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
