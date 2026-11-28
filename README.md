# pairwise-discgolf-flight-lie

## 领域

游戏、图形与多媒体

## 主题

飞盘高尔夫与风力落点

## 说明

蓄力时间戳采样、轨迹固定子步、阵风快照版本。

初始状态下 `game/discgolf.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
