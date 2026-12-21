---
title: Docker 磁盘清理盘点：47 个镜像 61 GB 的瘦身清单
date: 2026-12-21
category: 工具
tags: [Docker, WSL2, 磁盘清理, 运维]
draft: false
---

# Docker 磁盘清理盘点：47 个镜像 61 GB 的瘦身清单

> 学习大数据、数据库、AI 知识库和开源项目部署攒下的 Docker 环境，全量盘点了一遍：镜像 47 个共 61 GB、容器 40 个、数据卷 46 个，C 盘虚拟磁盘实占约 71 GB。本文是清理底账：哪些可以立删、哪些等决断、哪些数据绝不能动，以及「删了镜像 C 盘却不缩小」的压缩办法。

## 一、总账

| 类型 | 数量 | 占用 |
|---|---:|---:|
| 镜像 | 47 | 60.97 GB |
| 容器（写入层） | 40 | 4.72 GB |
| 数据卷 | 46 | 8.33 GB |
| 构建缓存 | 14 | 197 MB |

虚拟磁盘文件在 C 盘实占约 **71.3 GB**——比镜像+容器+卷加起来还大不少，这正是第五节要解决的问题。

## 二、可直接回收：无容器引用的闲置镜像（约 9 GB）

以下镜像目前没有任何容器引用，删除无副作用：

| 镜像 | 占用 | 用途 |
|---|---:|---|
| Dify API | 3.99 GB | AI 应用后端 |
| Dify Plugin Daemon | 2.14 GB | Dify 插件服务 |
| Dify Sandbox | 824 MB | 代码沙箱 |
| Dify Web | 478 MB | Dify 前端 |
| PostgreSQL Alpine | 392 MB | 数据库 |
| Ubuntu Squid | 303 MB | 网络代理 |
| Nginx | 240 MB | Web 服务器 |
| Weaviate | 234 MB | 向量数据库 |
| first-docker-web | 197 MB | 本地构建的练习项目 |
| Plane Proxy | 188 MB | 项目管理平台 |
| Redis / Valkey / BusyBox | 111 MB | 基础服务 |

Docker 自身统计这部分可回收约 **9.03 GB**。其中 first-docker-web 是本地构建的镜像，删之前确认源码还在（Docker 里删了就没有回头路）。

## 三、待决断：仍有关联容器的完整项目

这些项目还有容器挂着，按"以后是否继续用"逐个判断：

| 项目 | 镜像占用约 | 用途 | 备注 |
|---|---:|---|---|
| Apache Doris | 10.93 GB | 大数据分析数据库 | 容器写入层另占 2.55 GB |
| WeKnora | 10.59 GB | 腾讯 AI 知识库（含 ParadeDB） | 已导入整本书的语料，**建议保留** |
| Penpot | 5.35 GB | 类 Figma 设计工具 | MCP 工作流仍在用，**建议保留** |
| Spark（两版本） | 4.27 GB | 大数据计算 | |
| Elasticsearch | 2.16 GB | 搜索引擎 | |
| Minikube | 1.99 GB | Kubernetes 学习环境 | 数据卷另占 4.38 GB |
| Metabase | 1.81 GB | BI 数据可视化 | |
| Hasura | 1.70 GB | GraphQL 后端 | |
| Label Studio | 1.46 GB | AI 数据标注 | 有部署记录，可能复用 |
| Flink | 1.39 GB | 实时数据计算 | IoT 数据流项目的核心组件 |
| Kafka | 1.33 GB | 消息队列 | 同上 |
| ClickHouse | 1.26 GB | 分析型数据库 | |
| MySQL | 1.10 GB | 关系型数据库 | 本机另有原生 MySQL80 在 3306 |
| MongoDB | 1.10 GB | 文档数据库 | |
| Neo4j | 1.07 GB | 图数据库 | |
| HBase | 766 MB | 分布式数据库 | |
| SQLi-Labs | 641 MB | SQL 注入练习环境 | |

另有 Grafana、TDengine、MinIO、Redis、PostgreSQL 等环境，未一一列出。

注意：表里的占用是镜像大小，**镜像之间存在共享层，实际释放空间小于简单相加**。逐个删除时以 `docker system df` 的回收统计为准。

## 四、绝对不能删的数据

数据卷删除 = 项目数据永久丢失。以下卷和写入层先保留：

| 项目 | 额外占用 | 可能包含的内容 |
|---|---:|---|
| Minikube 数据卷 | 4.38 GB | Kubernetes 集群数据 |
| Doris 容器写入层 | 2.55 GB | 运行文件、日志 |
| Metabase 两个容器写入层 | 1.33 GB | 应用运行数据 |
| WeKnora 数据卷 | 1.11 GB | 知识库文件、数据库 |
| Neo4j 数据卷 | 541 MB | 图数据库数据 |
| Penpot 数据库卷 | 182 MB | 设计项目数据 |

清理整个项目时的习惯：`docker compose down` 不带 `-v` 只停服务不删数据，**先想清楚再决定要不要加 `-v`**。

## 五、知识点：删镜像 ≠ C 盘变小

WSL2 后端的 Docker 数据装在一个 ext4 虚拟磁盘里（`%LOCALAPPDATA%\Docker\wsl\disk\docker_data.vhdx`）。ext4 文件系统**只增不减**：镜像删掉后空间在 vhdx 内部变成空洞，文件本身不会自动收缩，必须手动压缩。

Windows 11 家庭版没有 `Optimize-VHD`（Hyper-V 模块的工具），用 diskpart 压缩：

1. Docker Desktop 完全退出（Quit），管理员 PowerShell 执行 `wsl --shutdown`
2. `diskpart`，依次执行：

```text
select vdisk file="%LOCALAPPDATA%\Docker\wsl\disk\docker_data.vhdx"
attach vdisk readonly
compact vdisk
detach vdisk
```

3. 重新启动 Docker Desktop

WSL 2.0+ 也可以开稀疏模式让 vhdx 自动回收：`wsl --manage docker-desktop --set-sparse true`（旧版 Docker 把数据放在单独的 `docker-desktop-data` 发行版里，对哪个发行版操作先用 `wsl -l -v` 确认）。压缩前顺手 `docker system prune` 清一遍悬空镜像和构建缓存，回收更彻底。

## 六、执行计划（分三批）

1. **第一批**：删第二节闲置镜像，立收 ~9 GB
2. **第二批**：不再使用的整项目下线——`docker compose down -v`（确认过再 -v）+ 删镜像 + 删卷；Penpot / WeKnora 这类仍在用的跳过
3. **第三批**：大数据环境（Doris / Spark / Flink / Kafka……）按后续学习需求定去留
4. **收尾**：按第五节压缩 vhdx，把空间真正还给 C 盘
