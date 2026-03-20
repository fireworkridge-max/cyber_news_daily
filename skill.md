---
name: cyber_news_daily
title: 全球网络安全早报
description: 每日自动获取全球主流网络安全媒体的最新事件报告。
version: 1.0.0
author: OpenClawUser
commands:
  - name: get_cyber_report
    description: 获取最新的全球网络安全新闻报告
    parameters:
      limit:
        type: integer
        description: 每个源获取的新闻数量
        default: 5
---

# 全球网络安全早报 Skill

此技能通过 RSS 订阅抓取 The Hacker News, BleepingComputer 等主流安全媒体的资讯。

### 使用方法
1. **即时获取**：直接对机器人说 "获取安全早报"
2. **定时获取**：通过系统的 cron 任务配置