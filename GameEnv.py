from collections import deque

UP, RIGHT, DOWN, LEFT = 0, 1, 2, 3
DIR_VEC = [(0, -1), (1, 0), (0, 1), (-1, 0)]

STRAIGHT, TURN_RIGHT, TURN_LEFT = 0, 1, 2

def turn(direction: int, action: int) -> int:
    if action == TURN_RIGHT:
        return (direction + 1) % 4
    if action == TURN_LEFT:
        return (direction + 3) % 4
    return direction 

class SnakeEnv:
    def __init__(self, width: int = 10, height: int = 10):
        # Basic game enviroment width and height
        self.w, self.h = width, height
        # Creating snakei6
        self.snake: deque = deque()
        self.body: set = set()
        self.direction = RIGHT

    # Snake step/move
    def step(self, action: int):
        self.direction = turn(self.direction, int(action))
        new_head = self._next_cell(self.snake[0], self.direction)
        
        tail = self.snake.pop()
        self.body.discard(tail)
        
        self.snake.appendleft(new_head)
        self.body.add(new_head)

    # This renders the snake environment      
    def render(self) -> str:
        grid = [["." for _ in range(self.w)] for _ in range(self.h)]
        for x, y in list(self.snake)[1:]:
            grid[y][x] = "o"
        hx, hy = self.snake[0]
        grid[hy][hx] = "^>v<"[self.direction]
        border = "+" + "-" * (2*self.w+1) + "+"
        rows = ["| "+" ".join(r) + " |" for r in grid]
        return "\n".join([border, *rows, border])
    
    # internals
    
    @staticmethod
    def _next_cell(cell, direction):
        dx, dy = DIR_VEC[direction]
        return cell[0] + dx, cell[1] + dy
    
env = SnakeEnv()
cx, cy = env.w // 2, env.h // 2
env.snake = deque([(cx, cy), (cx - 1, cy), (cx-2, cy)])
env.body = set(env.snake)

keys = {"w": STRAIGHT, "d": TURN_RIGHT, "a": TURN_LEFT}
while True:
    print(env.render())
    k = input("w/a/d> ").strip().lower()
    env.step(keys.get(k, STRAIGHT))