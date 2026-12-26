---
title: C 盘占用大扫描：444 GB 都被谁吃掉了
date: 2026-12-22
category: 工具
tags: [磁盘清理, Windows, Docker, 运维, 缓存清理]
draft: false
---

# C 盘占用大扫描：444 GB 都被谁吃掉了

> C 盘已用 **444.9 GB**、剩 **55.1 GB**，做了一次全盘目录扫描：大头是 **Docker 虚拟磁盘 + 本地 AI 模型缓存 + 剪映/开发工具缓存**。本文是占用排行榜和可安全清理的清单，光前 5 项就能清出 **80–110 GB**。

## 一、可清理大户排行榜（重点看前 5 名）

| 排名 | 目录 | 占用 | 是什么 & 怎么安全清 |
| :---: | :--- | :---: | :--- |
| **1** | `AppData\Local\Docker` | **71.46 GB** | **头号元凶**！Docker Desktop 的 WSL2 虚拟磁盘（`ext4.vhdx`）和旧镜像/构建缓存。清理旧镜像 + 压缩/迁移到 D 盘通常能瞬间腾出 **40–65 GB** |
| **2** | `C:\Users\yaya\.ollama` | **21.68 GB** | 本地 Ollama 下载的大模型权重，用 `ollama list` 查看后删掉不用的模型即可 |
| **3** | `AppData\Local\JianyingPro` | **12.40 GB** | 剪映缓存/代理文件，打开剪映设置里一键清理缓存即可释放大头 |
| **4** | `C:\Users\yaya\.cache` | **11.07 GB** | Hugging Face / PyTorch / pip 等下载缓存，删了需要时会自动重下 |
| **5** | `AppData\Local\uv` | **6.20 GB** | `uv` Python 包缓存，一行 `uv cache clean` 零风险清完 |
| **6** | `AppData\Roaming\npm` | **4.56 GB** | npm 全局包与缓存 |
| **7** | `AppData\Local\Temp` | **2.50 GB** | Windows 临时文件，可直接清 |
| **8** | `AppData\Local\ms-playwright` | **2.20 GB** | Playwright 浏览器内核缓存（不常用可清） |

> Docker 那 71 GB 的完整底账（47 个镜像逐一盘点、哪批能删、删后怎么用 diskpart 压缩 vhdx）单独写了一篇：[Docker 磁盘清理盘点：47 个镜像 61 GB 的瘦身清单](/entries/2026-12-21-docker-cleanup-inventory/)。

## 二、系统与常规软件占用（一般不用动）

- **系统与程序本体**：`C:\Windows`（41.8 GB）+ `Program Files`（55.4 GB）+ `AppData\Local\Programs`（19.1 GB）+ `ProgramData`（13.9 GB）+ `pagefile.sys`（12.5 GB）≈ **143 GB**
- **个人文件与常用软件数据**：`Documents`（9.5 GB）、`WPSDrive`（5.0 GB）、`.vscode`（6.8 GB）、`Android/.android`（9.0 GB）、`Google`（6.6 GB）、`Huawei`（6.9 GB）、`Microsoft`（6.8 GB）、`wsl`（4.8 GB）、`.gemini`（4.6 GB）、`Downloads`（3.7 GB）、`Desktop`（3.8 GB）

## 三、清理原则

- **先盘点后动手**：缓存类（uv / pip / npm / Temp / Playwright）闭眼清，零风险；模型权重类（Ollama / HF）先 `list` 看清单再删；Docker 先删镜像再压缩 vhdx，顺序不能反。
- **删完 vhdx 必须压缩**：Docker 删镜像后 `ext4.vhdx` 不会自动缩小，要用 `diskpart` 的 `compact vdisk` 回收空间。
- **扫描时跳过符号链接**：NTFS junction（如 `Documents` 里的重定向）会让扫描器重复计数，多线程扫描还要排除 `pagefile.sys` 这类系统文件干扰。
