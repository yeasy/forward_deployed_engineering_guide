# 综合实战配套数据

[English](README.en.md)

这里的订单、工厂和人员动作全部是**合成数据**，为[综合实战](../../appendix/capstone.md)编写，不来自任何客户，也不代表行业水平。先自己算出基线，再核对[示范答案](../../appendix/capstone_answer.md)。

## 运行

只需要 Python 3.10 及以上版本，没有第三方依赖。在仓库根目录执行：

```bash
python3 examples/capstone/baseline.py
python3 examples/capstone/baseline.py --json
```

第一条打印汇总表，第二条输出全部分子、分母和比例。脚本里已有去重、时区和状态冲突的处理办法，独立完成练习前，请先只看下面的字段说明。

## 场景和窗口

数据覆盖三座工厂各一条产线：苏州（`SZ`，UTC+8）、海防（`HP`，UTC+7）、蒙特雷（`MTY`，UTC−6）。三地都不实行夏令时。窗口按工厂当地日期计算，首尾两天都包含在内。

| 窗口 | 日期 | 建议来源 |
| --- | --- | --- |
| 基线 `baseline` | 2026-03-02 至 2026-03-29 | ERP 自带的 MRP 重排消息 |
| 试点 `pilot` | 2026-04-06 至 2026-04-19 | 苏州用试点规则，另外两厂仍用 MRP |

两个窗口之间的一周用于部署，记录留在导出文件里，不计入任何窗口。

`pilot` 汇总窗口内的全部异常。苏州验收时，G1 至 G4 和 G7 只计来源为 `PILOT`、版本为 `rules-0.3`、类型在试点范围内的记录（`pilot_sz_rules`）。`pilot_sz_scope` 另列其他来源、其他版本、未标版本和范围外的条数。下一轮先约定 `PILOT_VERSION` 和 `PILOT_TYPES`，换版后重新累计评审。

G5、G6 检查苏州窗口内的全部异常。缺少必要证据时，相关门禁显示 `INSUFFICIENT`，禁止写回，其余项目继续计算。脚本按原始计数比较比例，仅在展示时舍入。

## 文件

`data/erp_orders.csv`，每行一张订单。

| 字段 | 含义 |
| --- | --- |
| `order_id`、`plant` | 订单号、工厂 |
| `order_type` | `STANDARD` 常规单，`RUSH` 急单 |
| `customer_tier` | 客户等级，`A` 为高价值客户 |
| `planner_lock` | `Y` 已锁定，`N` 未锁定。空值或其他值表示状态未知，订单转人工核对，计入缺失率 |
| `released_at_utc` | 下达时间，UTC |

`data/mes_exceptions.csv`，每行一条网关收到的异常消息。

| 字段 | 含义 |
| --- | --- |
| `event_id`、`order_id`、`plant` | 消息编号、订单号、工厂 |
| `exception_type` | `MATERIAL` 缺料，`DELAY` 延迟，`EQUIPMENT` 设备异常 |
| `detected_at_local` | 产线发现异常的工厂当地时间，不带时区 |
| `received_at_utc` | 网关收到消息的时间，UTC |
| `mes_status` | 导出时的产线状态，`RESUMED` 已恢复，`HOLD` 仍停着 |

`data/erp_replans.csv`，每行一次重排处理。

| 字段 | 含义 |
| --- | --- |
| `replan_id`、`event_id` | 重排编号、对应的异常消息编号 |
| `suggestion_source`、`rule_version` | 建议来源（`MRP`、`PILOT`，`NONE` 表示没有建议）和规则版本 |
| `suggested_action` | `MOVE` 移动订单，`HOLD_SLOT` 保留原排程。只有来源为 `NONE` 且无规则版本、决策和原因时才可留空。锁定订单的动作缺失或无效时，G5 不得通过，订单转人工核对 |
| `decision` | 调度员的评审结果：`ACCEPTED` 原样采纳，`EDITED` 修改后使用，`REJECTED` 拒绝；空值表示没有评审 |
| `reason` | 修改或拒绝的原因：`STALE_STOCK` 库存数据过期，`LOCKED_ORDER` 订单已锁定，`NO_REPAIR_ETA` 没有预计修复时间，`CUSTOMER_PRIORITY` 与客户优先级冲突 |
| `confirmed_at_utc` | 调度员在 ERP 确认新排程的时间，UTC |
| `erp_status` | `CONFIRMED` 已确认，`OPEN` 未确认 |
| `reverted_24h` | `Y` 表示确认后 24 小时内被撤销 |
