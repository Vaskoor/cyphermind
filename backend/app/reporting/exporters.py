# Engagement report rendering: markdown and JSON.
# Findings come from the findings store; severity ordering follows the
# standard critical-high-medium-low scale.

SEVERITY_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}


def sort_findings(findings):
    return sorted(findings, key=lambda f: SEVERITY_ORDER.get(str(f.get("severity", "info")).lower(), 9))


def to_markdown(engagement, findings):
    ordered = sort_findings(findings)
    lines = [
        "# Security Assessment Report",
        "",
        f"**Engagement:** {engagement.get('name', 'Unnamed')}",
        f"**Scope:** {engagement.get('scope', 'n/a')}",
        f"**Date:** {engagement.get('date', '')}",
        "",
        "## Executive summary",
        "",
        f"{len(ordered)} findings reported. "
        f"{sum(1 for f in ordered if str(f.get('severity','')).lower() in ('critical','high'))} rated high or critical.",
        "",
        "## Findings",
        "",
    ]
    for i, f in enumerate(ordered, start=1):
        lines.append(f"### {i}. {f.get('title', 'Untitled')} [{str(f.get('severity', 'info')).upper()}]")
        lines.append("")
        if f.get("asset"):
            lines.append(f"- **Asset:** {f['asset']}")
        if f.get("evidence"):
            lines.append(f"- **Evidence:** {f['evidence']}")
        if f.get("remediation"):
            lines.append(f"- **Remediation:** {f['remediation']}")
        lines.append("")
    return "\n".join(lines)


def to_json(engagement, findings):
    import json
    return json.dumps({
        "engagement": engagement,
        "findings": sort_findings(findings),
        "counts": _counts(findings),
    }, indent=2)


def _counts(findings):
    counts = {"critical": 0, "high": 0, "medium": 0, "low": 0, "info": 0}
    for f in findings:
        key = str(f.get("severity", "info")).lower()
        if key in counts:
            counts[key] += 1
    return counts
