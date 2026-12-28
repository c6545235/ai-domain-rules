# ai-domain-rules

为 Honk (dae) / OpenClash / mihomo 维护的 AI 服务域名分流列表，避免 AI 域名漏进香港节点或被 `cloudflare` 分类抢匹配。

## 为什么需要它

很多规则集里 `openai.com`、`qwenwork.com` 等使用 Cloudflare CDN 的域名会被 `geosite:cloudflare` 或 `geolocation-!cn` 先匹配走，一旦落到香港节点就会被 OpenAI 拒绝（TLS 握手失败）。

本项目把海外 AI 域名单独列出，生成规则时统一加上 `(must)` 并建议放在 `cloudflare` 规则之前，强制走指定的 `AI` 策略组。

## 目录结构

- `lists/overseas-ai.txt`：海外 AI 域名（`suffix:` 后缀匹配，`full:` 精确匹配）
- `lists/domestic-ai.txt`：国内 AI 域名（建议直连）
- `scripts/build.py`：生成 `dist/` 下的 Honk `.dae` 片段和 Clash `payload` YAML
- `dist/honk-overseas-ai.dae`：可直接合并进 Honk `config.dae` 的 `routing {}` 顶部的规则
- `dist/clash-overseas-ai.yaml`：Clash / mihomo rule-provider 格式

## Honk 使用方式

1. 在 `config.dae` 的 `routing {` 内、`domain(geosite:cloudflare) -> Cloudflare` **之前**插入 `dist/honk-overseas-ai.dae` 的内容。
2. 确认 `routing {}` 最顶部的私网直连、`dip(geoip: private)` 等安全规则仍保留在前面（本生成片段建议放在 `dip(geoip: private)` 之后、`domain(geosite:cloudflare)` 之前）。
3. 在软路由上执行 `kill -HUP $(pidof honk-core)` 或重启 honk 服务热加载（dae/Honk 支持配置热重载，不中断已有连接）。

Raw 地址：
`https://raw.githubusercontent.com/c6545235/ai-domain-rules/main/dist/honk-overseas-ai.dae`

## 更新方式

修改 `lists/*.txt` 后本地运行 `python3 scripts/build.py`，或推送到 GitHub 让 Actions 自动重新生成 `dist/`。
