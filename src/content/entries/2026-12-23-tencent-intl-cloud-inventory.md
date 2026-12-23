---
title: 腾讯云国际站盘点：香港轻量服务器 + EdgeOne 资源清单
date: 2026-12-23
category: 工具
tags: [腾讯云, EdgeOne, 运维, CLI]
draft: false
---

# 腾讯云国际站盘点：香港轻量服务器 + EdgeOne 资源清单

> 把腾讯云国际站的三个操作通道全部验证了一遍：SSH 直连香港服务器、tccli 国际站 profile 查询、EdgeOne CLI 登录态，三个全部可用，且与国内站账号互不干扰。本文是资源盘点底账 + 多账号 CLI 共存的几个知识点。

## 一、通道验证结果

| 通道 | 入口 | 结果 |
|---|---|---|
| SSH 香港服务器 | `ssh pubreach-hk` | ✅ 直连成功 |
| tccli 国际站 | `tccli --profile intl` | ✅ 查询正常 |
| EdgeOne CLI | `edgeone` | ✅ 已登录，账号一致 |
| tccli 国内站 | `tccli --profile default` | ✅ 此前已验证 |
| 服务器 Caddy | — | ✅ 运行中 |

关键是这些通道**复用的都是本机同一套凭证**：`~/.ssh/config` 里的别名、tccli 的 profile 目录、edgeone 的登录态。AI 助手（Antigravity / Claude Code）拿到本机 shell 后可以零配置直接接管这些通道——本次全程只用只读命令验证，没有改动任何资源。

## 二、香港轻量服务器（Lighthouse）

| 项目 | 配置 |
|---|---|
| 实例名称 | Ubuntu-zcUh |
| 实例 ID | lhins-m2e8ddbb |
| 公网 IP | 43.129.x.x（已脱敏） |
| 规格 | 2 核 / 4 GB / 70 GB SSD |
| 带宽 | 30 Mbps |
| 到期日期 | 2027-01-23 |
| 自动续费 | ❌ 未开启 |
| 运行状态 | 🟢 正常 |

⚠️ 自动续费没开，2027-01 中旬前记得手动续费或补开自动续费。服务器上跑着 Caddy 托管静态站（pubreach.org），80/443 对外。

## 三、EdgeOne 资源

| 站点 | 套餐 | 状态 | 自动续费 |
|---|---|---|---|
| pubreach.org | Personal | 🟢 Active | ✅ 已开启 |
| makers-workspace | Free | 🟡 Pending | ❌ 未开启 |

两个套餐本身状态正常。makers-workspace 还在 Pending，后续要么推进部署要么先放着。

## 四、知识点：国内站 vs 国际站是两套独立账号

- 腾讯云国内站和国际站（intl.cloud.tencent.com）是**独立的账号体系**，资源、余额互不相通。同一台机器可以并存多套 tccli 凭证，靠 `--profile` 切换：

```bash
tccli configure list --profile default    # 国内站凭证
tccli configure list --profile intl       # 国际站凭证
tccli cvm DescribeInstances --profile intl   # 国际站查资源
```

- SSH 别名写在 `~/.ssh/config`：Host + 密钥/端口打包成一个短名字，换电脑只要搬这一个文件就复用全部登录习惯
- AI 助手接管云资源的正确姿势：先给 shell + 只读命令做验证，再逐项谈写权限；本次所有操作均为只读

## 五、AI 能接手的事

| 操作 | 状态 |
|---|---|
| SSH 远程管理香港服务器 | ✅ |
| 部署网站和后端程序 | ✅ |
| 配置 Caddy 反向代理 | ✅ |
| 检查服务器运行日志 | ✅ |
| 管理国内、国际两个账号 | ✅ |
| 查询 EdgeOne 域名及加速配置 | ✅ |
| 配置 CDN、DNS、HTTPS | 视写入权限 |
| 部署 EdgeOne Makers 项目 | 视部署权限 |

以后指挥 AI 干活只要说清目标环境：**国内站 `default` / 国际站 `intl` / 香港服务器 `pubreach-hk`**。
