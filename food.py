import random
from constants import GRID_WIDTH, GRID_HEIGHT


class Food:
    """食物，占据一个网格格子"""

    def __init__(self):
        self.position = (0, 0)  # 初始占位，spawn() 后会更新

    def spawn(self, snake_body):
        """在蛇身未占据的空位上随机生成食物位置"""
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if (x, y) not in snake_body:
                self.position = (x, y)
                break
