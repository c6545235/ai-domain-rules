#!/usr/bin/env python3
"""从 lists/*.txt 生成 Honk (dae) 与 Clash 可用的域名规则片段。

Honk 的 domain() 原生支持 suffix: 和 full: 语法，生成后直接放到 routing {} 顶部即可。
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LISTS = ROOT / "lists"
OUT = ROOT / "dist"


def load(path):
    return [s.strip() for s in path.read_text(encoding="utf-8").splitlines()
            if s.strip() and not s.strip().startswith("#")]


def build_dae(items, group, chunk=16):
    lines = [f"# {group} 规则，共 {len(items)} 个条目。放在 cloudflare 规则之前！"]
    for i in range(0, len(items), chunk):
        part = ", ".join(items[i:i + chunk])
        lines.append(f"    domain({part}) -> {group}(must)")
    return "\n".join(lines) + "\n"


def build_clash(items):
    out = ["payload:"]
    for it in items:
        if it.startswith("suffix:"):
            out.append(f"  - DOMAIN-SUFFIX,{it[7:]}")
        elif it.startswith("full:"):
            out.append(f"  - DOMAIN,{it[5:]}")
        else:
            out.append(f"  - DOMAIN-SUFFIX,{it}")
    return "\n".join(out) + "\n"


def main():
    OUT.mkdir(exist_ok=True)
    overseas = load(LISTS / "overseas-ai.txt")
    domestic = load(LISTS / "domestic-ai.txt")
    (OUT / "honk-overseas-ai.dae").write_text(build_dae(overseas, "AI"), encoding="utf-8")
    (OUT / "honk-domestic-ai.dae").write_text(build_dae(domestic, "direct"), encoding="utf-8")
    (OUT / "clash-overseas-ai.yaml").write_text(build_clash(overseas), encoding="utf-8")
    (OUT / "clash-domestic-ai.yaml").write_text(build_clash(domestic), encoding="utf-8")
    print(f"Built {len(overseas)} overseas and {len(domestic)} domestic domains.")


if __name__ == "__main__":
    main()
