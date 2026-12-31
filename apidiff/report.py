"""Generate JSON and Markdown reports."""

import json


def render_json(result: dict[str, list[tuple[str, ...]]]) -> str:
    """Render a comparison result as formatted JSON."""
    return json.dumps(result, ensure_ascii=False, indent=2) + "\n"


def _signature(signature: str) -> str:
    return f"`{signature}`" if signature else "—"


def render_markdown(
    result: dict[str, list[tuple[str, ...]]],
    old_label: str,
    new_label: str,
) -> str:
    """Render a comparison result as a Markdown report."""
    lines = [
        "# 公共 API 差异报告",
        "",
        f"- 旧版本：`{old_label}`",
        f"- 新版本：`{new_label}`",
        f"- 新增 API：{len(result['added'])}",
        f"- 删除 API：{len(result['removed'])}",
        f"- 签名变化：{len(result['changed'])}",
        "",
        "## 新增 API",
        "",
    ]

    if result["added"]:
        for kind, name, signature in result["added"]:
            lines.append(f"- `{kind}` `{name}` {_signature(signature)}")
    else:
        lines.append("（无）")

    lines.extend(["", "## 删除 API", ""])

    if result["removed"]:
        for kind, name, signature in result["removed"]:
            lines.append(f"- `{kind}` `{name}` {_signature(signature)}")
    else:
        lines.append("（无）")

    lines.extend(["", "## 签名变化", ""])

    if result["changed"]:
        for kind, name, old_signature, new_signature in result["changed"]:
            lines.append(
                f"- `{kind}` `{name}`："
                f"{_signature(old_signature)} → {_signature(new_signature)}"
            )
    else:
        lines.append("（无）")

    return "\n".join(lines) + "\n"
