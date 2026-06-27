#!/usr/bin/env python3
"""校验 draw.io XML 结构是否合法、可被 draw.io 打开。

用法：
    python validate_drawio.py path/to/diagram.drawio

检查：根 <mxGraphModel> / <mxfile> 标签、节点与连线引用完整性（edge 的 source/target 指向已存在的节点）、
重复 id。返回非空报错列表即不合格。只用 Python 标准库。
"""
from __future__ import annotations

import sys
import xml.etree.ElementTree as ET


def validate(path: str) -> list[str]:
    errors: list[str] = []
    try:
        tree = ET.parse(path)
    except (ET.ParseError, FileNotFoundError, OSError) as e:
        return [f"XML 解析失败: {e}"]

    root = tree.getroot()
    # 支持 <mxfile><diagram><mxGraphModel> 或直接 <mxGraphModel>
    model = root if root.tag == "mxGraphModel" else root.find(".//mxGraphModel")
    if model is None:
        return ["未找到 <mxGraphModel> 根节点；不是合法 draw.io 文件"]

    cells = model.findall(".//mxCell")
    if not cells:
        errors.append("没有任何 <mxCell> 节点（空图）")

    ids: set[str] = set()
    for c in cells:
        cid = c.get("id")
        if cid is None:
            errors.append("存在缺少 id 的 mxCell")
            continue
        if cid in ids:
            errors.append(f"重复的 cell id: {cid}")
        ids.add(cid)

    # 连线引用完整性
    for c in cells:
        if c.get("edge") == "1":
            for ref in ("source", "target"):
                rid = c.get(ref)
                if rid and rid not in ids:
                    errors.append(f"连线 {c.get('id')} 的 {ref}={rid} 指向不存在的节点")

    # 文字非空检查（warning 级，仅提示）
    titled = [c for c in cells if c.get("vertex") == "1" and (c.get("value") or "").strip()]
    if cells and not titled:
        errors.append("提示：所有节点 value 为空，图中无文字")

    return errors


def main():
    if len(sys.argv) != 2:
        print("用法: python validate_drawio.py path/to/diagram.drawio")
        sys.exit(2)
    errors = validate(sys.argv[1])
    if errors:
        print("❌ 校验未通过:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ draw.io 结构校验通过")


if __name__ == "__main__":
    main()
