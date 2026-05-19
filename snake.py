from constants import GRID_WIDTH, GRID_HEIGHT, RIGHT


class Snake:
    """贪吃蛇，身体为 (x, y) 网格坐标列表，头部在索引 0"""

    def __init__(self):
        # 初始位置：屏幕中央，长度为 3，朝右
        center_x = GRID_WIDTH // 2
        center_y = GRID_HEIGHT // 2
        self.body = [
            (center_x, center_y),
            (center_x - 1, center_y),
            (center_x - 2, center_y),
        ]
        self.direction = RIGHT   # 当前移动方向
        self.growing = False     # 是否处于生长状态（吃到食物后为 True）

    def move(self):
        """向前移动一格：头部插入新位置，若未在生长则移除尾部"""
        head_x, head_y = self.body[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)
        self.body.insert(0, new_head)
        if not self.growing:
            self.body.pop()      # 未生长则移除尾部，保持长度不变
        else:
            self.growing = False # 生长完成后复位标志

    def grow(self):
        """标记蛇在下一步移动时需要生长（尾部不弹出）"""
        self.growing = True

    def set_direction(self, new_dir):
        """设置新方向，阻止 180 度掉头（新旧方向之和不为 (0,0) 即可）"""
        if (new_dir[0] + self.direction[0], new_dir[1] + self.direction[1]) != (0, 0):
            self.direction = new_dir
