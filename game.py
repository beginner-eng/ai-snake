import pygame
import sys

from constants import (
    CELL_SIZE,
    GRID_WIDTH,
    GRID_HEIGHT,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    FPS,
    MOVE_INTERVAL,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    THEMES,
    WHITE,
    BLACK,
    GRAY,
    GAME_OVER_OVERLAY,
)
from settings_manager import load_settings, save_settings
from snake import Snake
from food import Food


class Game:
    """游戏主类，管理状态机（菜单/设置/游戏中）、渲染和主循环"""

    def __init__(self):
        # 初始化 Pygame
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake")
        self.clock = pygame.time.Clock()

        # 三种字号字体
        self.font = pygame.font.SysFont("arial", 24)
        self.small_font = pygame.font.SysFont("arial", 18)
        self.big_font = pygame.font.SysFont("arial", 48)

        # 加载持久化设置
        self.highscore, self.theme_index = load_settings()
        self.theme = THEMES[self.theme_index]
        self.state = "menu"  # 状态机："menu" | "settings" | "playing"
        self.reset()

    def reset(self):
        """重置游戏状态，开始新一局"""
        self.snake = Snake()
        self.food = Food()
        self.food.spawn(self.snake.body)
        self.score = 0
        self.game_over = False
        self.frame_count = 0

    # ── 菜单 ──────────────────────────────────────────────────────────

    def menu_handle_events(self):
        """处理菜单界面的输入事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    self.state = "playing"    # 回车开始游戏
                elif event.key == pygame.K_s:
                    self.state = "settings"   # S 键进入设置
        return True

    def menu_draw(self):
        """绘制菜单界面"""
        self.screen.fill((15, 15, 25))
        t = self.theme

        # 标题
        title = self.big_font.render("SNAKE", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
        self.screen.blit(title, title_rect)

        # 当前主题名称
        theme_line = self.font.render(f"Theme: {t['name']}", True, GRAY)
        theme_rect = theme_line.get_rect(center=(SCREEN_WIDTH // 2, 170))
        self.screen.blit(theme_line, theme_rect)

        # 最高分
        hs = self.font.render(f"High Score: {self.highscore}", True, GRAY)
        hs_rect = hs.get_rect(center=(SCREEN_WIDTH // 2, 210))
        self.screen.blit(hs, hs_rect)

        # 当前主题的小预览区（含迷你蛇和食物）
        preview_area = pygame.Rect(SCREEN_WIDTH // 2 - 100, 260, 200, 120)
        pygame.draw.rect(self.screen, t["bg"], preview_area)
        # 网格线
        for gx in range(preview_area.left, preview_area.right, 20):
            pygame.draw.line(self.screen, t["grid"], (gx, preview_area.top), (gx, preview_area.bottom))
        for gy in range(preview_area.top, preview_area.bottom, 20):
            pygame.draw.line(self.screen, t["grid"], (preview_area.left, gy), (preview_area.right, gy))
        # 迷你蛇（3 格长）
        px, py = preview_area.left + 60, preview_area.top + 60
        for i in range(3):
            sr = pygame.Rect(px - i * 20, py, 20, 20)
            color = t["snake_head"] if i == 0 else t["snake_body"]
            pygame.draw.rect(self.screen, color, sr)
            pygame.draw.rect(self.screen, BLACK, sr, 1)
        # 迷你食物
        fr = pygame.Rect(px + 80, py, 20, 20)
        pygame.draw.rect(self.screen, t["food"], fr)
        pygame.draw.rect(self.screen, BLACK, fr, 1)

        # 操作提示
        start = self.font.render("Press ENTER to play", True, WHITE)
        start_rect = start.get_rect(center=(SCREEN_WIDTH // 2, 430))
        self.screen.blit(start, start_rect)

        settings_hint = self.font.render("Press S for Settings", True, GRAY)
        set_rect = settings_hint.get_rect(center=(SCREEN_WIDTH // 2, 470))
        self.screen.blit(settings_hint, set_rect)

        pygame.display.flip()

    # ── 设置 ──────────────────────────────────────────────────────────

    def settings_handle_events(self):
        """处理设置界面的输入事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_ESCAPE, pygame.K_s):
                    # 保存设置并返回菜单
                    save_settings(self.highscore, self.theme_index)
                    self.state = "menu"
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    # 向左切换主题
                    self.theme_index = (self.theme_index - 1) % len(THEMES)
                    self.theme = THEMES[self.theme_index]
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    # 向右切换主题
                    self.theme_index = (self.theme_index + 1) % len(THEMES)
                    self.theme = THEMES[self.theme_index]
        return True

    def settings_draw(self):
        """绘制设置界面"""
        self.screen.fill((15, 15, 25))
        t = self.theme

        # 标题
        title = self.big_font.render("SETTINGS", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 60))
        self.screen.blit(title, title_rect)

        # 操作说明
        label = self.font.render("Select theme (A/D or Left/Right):", True, GRAY)
        label_rect = label.get_rect(center=(SCREEN_WIDTH // 2, 130))
        self.screen.blit(label, label_rect)

        # 当前主题名
        theme_name = self.big_font.render(t["name"], True, WHITE)
        name_rect = theme_name.get_rect(center=(SCREEN_WIDTH // 2, 180))
        self.screen.blit(theme_name, name_rect)

        # 五种颜色预览方块
        previews = [
            ("BG", t["bg"]),
            ("Grid", t["grid"]),
            ("Head", t["snake_head"]),
            ("Body", t["snake_body"]),
            ("Food", t["food"]),
        ]
        start_x = SCREEN_WIDTH // 2 - (len(previews) * 80) // 2
        for i, (text, color) in enumerate(previews):
            x = start_x + i * 80
            rect = pygame.Rect(x, 220, 60, 60)
            pygame.draw.rect(self.screen, color, rect)
            pygame.draw.rect(self.screen, WHITE, rect, 2)
            txt = self.small_font.render(text, True, WHITE)
            txt_rect = txt.get_rect(center=(x + 30, 225))
            self.screen.blit(txt, txt_rect)
            pygame.draw.rect(self.screen, BLACK, txt_rect)

        # 游戏预览区
        preview_area = pygame.Rect(SCREEN_WIDTH // 2 - 100, 300, 200, 140)
        pygame.draw.rect(self.screen, t["bg"], preview_area)
        for gx in range(preview_area.left, preview_area.right, 20):
            pygame.draw.line(self.screen, t["grid"], (gx, preview_area.top), (gx, preview_area.bottom))
        for gy in range(preview_area.top, preview_area.bottom, 20):
            pygame.draw.line(self.screen, t["grid"], (preview_area.left, gy), (preview_area.right, gy))
        px, py = preview_area.left + 60, preview_area.top + 70
        for i in range(3):
            sr = pygame.Rect(px - i * 20, py, 20, 20)
            color = t["snake_head"] if i == 0 else t["snake_body"]
            pygame.draw.rect(self.screen, color, sr)
            pygame.draw.rect(self.screen, BLACK, sr, 1)
        fr = pygame.Rect(px + 80, py, 20, 20)
        pygame.draw.rect(self.screen, t["food"], fr)
        pygame.draw.rect(self.screen, BLACK, fr, 1)

        # 返回提示
        hint = self.font.render("Press ENTER / ESC to save and go back", True, WHITE)
        hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, 490))
        self.screen.blit(hint, hint_rect)

        pygame.display.flip()

    # ── 游戏中 ────────────────────────────────────────────────────────

    def handle_events(self):
        """处理游戏中的输入事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if self.game_over:
                    if event.key == pygame.K_SPACE:
                        self.reset()  # 游戏结束后按空格重来
                else:
                    # 方向键 / WASD 控制蛇的移动方向
                    if event.key in (pygame.K_UP, pygame.K_w):
                        self.snake.set_direction(UP)
                    elif event.key in (pygame.K_DOWN, pygame.K_s):
                        self.snake.set_direction(DOWN)
                    elif event.key in (pygame.K_LEFT, pygame.K_a):
                        self.snake.set_direction(LEFT)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d):
                        self.snake.set_direction(RIGHT)
        return True

    def update(self):
        """更新游戏逻辑：移动蛇、检测碰撞和吃食物"""
        if self.game_over:
            return

        self.frame_count += 1
        if self.frame_count % MOVE_INTERVAL != 0:
            return  # 未到移动间隔，跳过

        self.snake.move()
        head = self.snake.body[0]

        # 检测撞墙
        x, y = head
        if x < 0 or x >= GRID_WIDTH or y < 0 or y >= GRID_HEIGHT:
            self._end_game()
            return

        # 检测撞到自己
        if head in self.snake.body[1:]:
            self._end_game()
            return

        # 检测吃到食物
        if head == self.food.position:
            self.snake.grow()
            self.score += 10
            self.food.spawn(self.snake.body)

    def _end_game(self):
        """结束游戏，如有新纪录则保存"""
        self.game_over = True
        if self.score > self.highscore:
            self.highscore = self.score
            save_settings(self.highscore, self.theme_index)

    def draw_grid(self):
        """绘制游戏区域的网格线"""
        t = self.theme
        for x in range(0, SCREEN_WIDTH, CELL_SIZE):
            pygame.draw.line(self.screen, t["grid"], (x, 40), (x, SCREEN_HEIGHT))
        for y in range(40, SCREEN_HEIGHT, CELL_SIZE):
            pygame.draw.line(self.screen, t["grid"], (0, y), (SCREEN_WIDTH, y))

    def draw(self):
        """绘制游戏画面"""
        t = self.theme
        self.screen.fill(t["bg"])

        # 顶部分数栏
        score_text = f"Score: {self.score}   High: {self.highscore}"
        score_surf = self.font.render(score_text, True, WHITE)
        self.screen.blit(score_surf, (10, 8))

        self.draw_grid()

        # 食物
        fx, fy = self.food.position
        food_rect = pygame.Rect(fx * CELL_SIZE, fy * CELL_SIZE + 40, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(self.screen, t["food"], food_rect)
        pygame.draw.rect(self.screen, BLACK, food_rect, 1)

        # 蛇（头部用 head 颜色，身体用 body 颜色）
        for i, (sx, sy) in enumerate(self.snake.body):
            rect = pygame.Rect(sx * CELL_SIZE, sy * CELL_SIZE + 40, CELL_SIZE, CELL_SIZE)
            color = t["snake_head"] if i == 0 else t["snake_body"]
            pygame.draw.rect(self.screen, color, rect)
            pygame.draw.rect(self.screen, BLACK, rect, 1)

        # 游戏结束遮罩层
        if self.game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill(GAME_OVER_OVERLAY)
            self.screen.blit(overlay, (0, 0))

            go_surf = self.big_font.render("GAME OVER", True, WHITE)
            go_rect = go_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40))
            self.screen.blit(go_surf, go_rect)

            score_surf = self.font.render(f"Score: {self.score}", True, WHITE)
            score_rect = score_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 5))
            self.screen.blit(score_surf, score_rect)

            new_hs = ""
            if self.score >= self.highscore:
                new_hs = "  NEW HIGH SCORE!"
            hs_surf = self.font.render(f"High Score: {self.highscore}{new_hs}", True, WHITE)
            hs_rect = hs_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 35))
            self.screen.blit(hs_surf, hs_rect)

            hint_surf = self.font.render("Press SPACE to restart", True, WHITE)
            hint_rect = hint_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70))
            self.screen.blit(hint_surf, hint_rect)

        pygame.display.flip()

    # ── 主循环 ────────────────────────────────────────────────────────

    def run(self):
        """主游戏循环，根据状态机分发到不同界面"""
        running = True
        while running:
            if self.state == "menu":
                running = self.menu_handle_events()
                self.menu_draw()
            elif self.state == "settings":
                running = self.settings_handle_events()
                self.settings_draw()
            else:  # "playing"
                running = self.handle_events()
                self.update()
                self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()
