# 游戏常量
CELL_SIZE = 20                     # 每个格子的像素大小
GRID_WIDTH = 15                    # 网格宽度（格子数）
GRID_HEIGHT = 10                   # 网格高度（格子数）
SCREEN_WIDTH = CELL_SIZE * GRID_WIDTH
SCREEN_HEIGHT = CELL_SIZE * GRID_HEIGHT + 40  # 顶部留 40 像素显示分数
FPS = 60                           # 帧率
MOVE_INTERVAL = 12                 # 蛇每 12 帧移动一次 → 每秒 5 步

# 方向向量
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# 颜色主题列表
THEMES = [
    {
        "name": "Classic",         # 经典绿
        "bg": (20, 50, 20),        # 背景色
        "grid": (30, 70, 30),      # 网格线颜色
        "snake_head": (0, 80, 0),  # 蛇头颜色
        "snake_body": (0, 200, 0), # 蛇身颜色
        "food": (220, 30, 30),     # 食物颜色
    },
    {
        "name": "Ocean",           # 海洋蓝
        "bg": (10, 30, 60),
        "grid": (20, 50, 90),
        "snake_head": (0, 60, 120),
        "snake_body": (30, 144, 255),
        "food": (255, 140, 0),
    },
    {
        "name": "Sunset",          # 日落橙
        "bg": (40, 20, 30),
        "grid": (70, 35, 45),
        "snake_head": (80, 40, 10),
        "snake_body": (255, 200, 50),
        "food": (180, 50, 200),
    },
    {
        "name": "Neon",            # 霓虹
        "bg": (10, 10, 10),
        "grid": (30, 30, 30),
        "snake_head": (0, 180, 180),
        "snake_body": (0, 255, 255),
        "food": (255, 0, 255),
    },
]

# 通用颜色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (150, 150, 150)
GAME_OVER_OVERLAY = (0, 0, 0, 180)  # 半透明黑色遮罩

SETTINGS_FILE = "settings.json"      # 持久化设置文件路径
