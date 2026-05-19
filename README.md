# 🐍 Snake — 100% AI 编程实验

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Pygame](https://img.shields.io/badge/Pygame-2.x-green.svg)](https://www.pygame.org/)
[![AI-Generated](https://img.shields.io/badge/AI%20Generated-100%25-purple.svg)](https://claude.ai/code)

> **这个项目的每一行代码都由 AI 编写。人没有手动写下一行代码，也没有修改过任何一行代码。**
>
> 所有的开发工作通过自然语言指令完成：描述需求 → AI 生成代码 → 运行测试 → 反馈修正。这是一次关于"编程的未来可能是什么样"的实验。

## 什么是这个项目

经典贪吃蛇游戏，由 Python + Pygame 实现。支持多种颜色主题、最高分持久化、完整的菜单系统。

但它**不是**一个用来展示贪吃蛇写得有多好的项目——它是一个用来展示**人如何与 AI 协作构建软件**的项目。

## 构建过程

整个开发过程在人机对话中完成，大致流程如下：

1. **描述需求** — 用自然语言告诉 AI 想要什么："写一个贪吃蛇游戏，要有菜单、设置、多种颜色主题"
2. **AI 生成代码** — Claude Code 读取项目上下文，直接生成完整的 Python 模块
3. **运行 & 测试** — 人运行 `python main.py`，观察游戏行为
4. **反馈 & 迭代** — 发现问题后用自然语言描述："蛇撞墙后没有重新开始，加一个游戏结束画面"
5. **重复** — 直到游戏功能完整、体验流畅

整个过程没有打开过代码编辑器手动修改任何文件。所有的代码编写、重构、bug 修复都由 AI 完成。

## 快速开始

```bash
# 安装依赖
pip install pygame

# 运行游戏
python main.py
```

依赖 `pygame`（已在 2.6.1、Python 3.10 下测试）。

## 操作按键

| 按键 | 场景 | 功能 |
|------|------|------|
| Enter | 主菜单 | 开始游戏 |
| S | 主菜单 | 打开设置 |
| A/D 或 ←/→ | 设置 | 切换颜色主题 |
| Enter / Esc / S | 设置 | 保存并返回 |
| WASD / 方向键 | 游戏中 | 控制蛇的方向 |
| 空格 | 游戏结束 | 重新开始 |

## 颜色主题

| 主题 | 风格 |
|------|------|
| Classic | 经典绿 |
| Ocean | 海洋蓝 |
| Sunset | 日落橙 |
| Neon | 霓虹 |

设置会自动保存到 `settings.json`。

## 项目结构

```
snake/
├── main.py              # 入口
├── constants.py          # 网格/帧率/方向/颜色/主题常量
├── game.py               # Game 类 — 状态机、渲染、主循环
├── snake.py              # Snake 类 — 身体链表、移动、方向控制
├── food.py               # Food 类 — 随机生成（避开蛇身）
├── settings_manager.py   # 设置/最高分读写
├── settings.json         # 持久化数据
└── README.md
```

6 个 Python 模块，总计约 400 行代码。

## 游戏机制

- 60 FPS 渲染循环，蛇每 12 帧移动一步（每秒 5 步）
- 输入基于事件（`KEYDOWN`），方向键和 WASD 均可操控
- 180° 掉头被阻止（不会撞到自己）
- 撞墙或撞到蛇身 → 游戏结束，空格重新开始
- 打破最高分自动保存

## License

MIT
