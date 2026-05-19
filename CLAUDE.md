# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目

Python + Pygame 经典贪吃蛇游戏。

## 运行

```bash
python main.py
```

依赖 `pygame`（已在 2.6.1、Python 3.10 下测试）。

## 架构

项目已拆分为 6 个模块，所有中文注释：

| 文件 | 内容 |
|------|------|
| `main.py` | 入口，创建 `Game` 并调用 `run()` |
| `constants.py` | 网格/帧率/方向向量/颜色/主题/设置文件路径等常量 |
| `settings_manager.py` | `load_settings()` / `save_settings()` 读写 `settings.json` |
| `snake.py` | `Snake` 类 — 身体为 `(x,y)` 网格坐标列表，头部在索引 0 |
| `food.py` | `Food` 类 — 单个格子，随机生成在蛇身未占据的位置 |
| `game.py` | `Game` 类 — 管理状态机、渲染和主循环 |

### Snake 关键机制
- `body` 是 `(x, y)` 列表，头部在索引 0
- `growing` 为 `True` 时尾部不弹出，移动后复位为 `False`
- `set_direction` 阻止 180 度掉头（新旧方向向量之和为 `(0,0)` 则忽略）

### Game 状态机
`self.state` 在 `"menu"` → `"settings"` → `"playing"` 之间切换，`run()` 主循环根据状态分发到对应的 `handle_events` / `draw` 方法。

## 游戏循环

以 60 FPS 运行以保证输入响应及时，但蛇每隔 `MOVE_INTERVAL` 帧才移动一次（12 帧 → 每秒 5 步）。输入基于事件（`KEYDOWN`）而非轮询。方向键和 WASD 均可操控。

## 持久化

`settings.json` 存储 `highscore`（整数）和 `theme_index`（整数，对应 `THEMES` 列表索引）。启动时通过 `load_settings()` 加载，破纪录或退出设置界面时通过 `save_settings()` 保存。

## 主题

`THEMES` 是模块级字典列表，每项包含键：`name`、`bg`、`grid`、`snake_head`、`snake_body`、`food`。`self.theme` 始终引用 `THEMES[self.theme_index]`，不是拷贝，所以修改主题内容会全局生效。

## 按键

| 按键 | 场景 | 功能 |
|------|------|------|
| Enter | 主菜单 | 开始游戏 |
| S | 主菜单 | 打开设置 |
| Enter/Esc/S | 设置 | 保存并返回主菜单 |
| WASD / 方向键 | 游戏中 | 改变蛇的方向 |
| 空格 | 游戏结束 | 重新开始 |
