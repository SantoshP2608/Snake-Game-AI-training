from collections import deque

UP, RIGHT, DOWN, LEFT = 0, 1, 2, 3

class SnakeEnv:
    def __init__(self, width: int = 10, height: int = 10):
        # Basic game enviroment width and height
        self.w, self.h = width, height
        # Creating snake
        self.snake: deque = deque()
        self.body: set = set()
        self.direction = RIGHT
        
    # This renders the snake environment      
    def render(self) -> str:
        grid = [["." for _ in range(self.w)] for _ in range(self.h)]
        for x, y in list(self.snake)[1:]:
            grid[y][x] = "o"
        hx, hy = self.snake[0]
        grid[hx][hy] = "^>v<"[self.direction]
        border = "+" + "-" * (2*self.w+1) + "+"
        rows = ["| "+" ".join(r) + " |" for r in grid]
        return "\n".join([border, *rows, border])
    
env = SnakeEnv()
cx, cy = env.w // 2, env.h // 2
env.snake = deque([(cx, cy), (cx - 1, cy), (cx-2, cy)])
env.set = set(env.snake)
print(env.render())