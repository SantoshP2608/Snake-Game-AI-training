from collections import deque
from typing import Optional

UP, RIGHT, DOWN, LEFT = 0, 1, 2, 3
DIR_VEC = [(0, -1), (1, 0), (0, 1), (-1, 0)]

STRAIGHT, TURN_RIGHT, TURN_LEFT = 0, 1, 2

# Random number generating class
class LCG32:
    def __init__(self, seed: int):
        self.state = seed & 0xFFFFFFFF
    
    def next_u32(self) -> int:
        self.state = (self.state * 1664525 + 1013904223) & 0xFFFFFFFF
        return self.state
    
    def randint(self, n: int) -> int:
        return (self.next_u32() >> 8) % n

def turn(direction: int, action: int) -> int:
    if action == TURN_RIGHT:
        return (direction + 1) % 4
    if action == TURN_LEFT:
        return (direction + 3) % 4
    return direction 

class SnakeEnv:
    def __init__(self, width: int = 10, height: int = 10, seed: int = 0, idle_factor: int = 100):
        # Basic game enviroment width and height
        self.w, self.h = width, height
        self.idle_factor = idle_factor
        # Random number generator (for food generation at random places)
        self.rng = LCG32(seed)
        # Creating snake
        self.snake: deque = deque()
        self.body: set = set()
        self.direction = RIGHT
        self.food = None
        # Score and steps
        self.score = 0
        self.steps = 0
        self.steps_since_food = 0

    def reset(self, seed: Optional[int] = None):
        if seed is not None:
            self.rng = LCG32(seed = 42)
        
        cx, cy = self.w // 2, self.h // 2
        self.direction = RIGHT
        self.snake = deque([(cx, cy), (cx - 1, cy), (cx-2, cy)])
        self.body = set(self.snake)
        self.score = 0
        self.steps = 0
        self.steps_since_food = 0
        self._spawn_food()

    # Snake step/move
    def step(self, action: int):
        self.direction = turn(self.direction, int(action))
        new_head = self._next_cell(self.snake[0], self.direction)
        truncated = False
        
        self.steps += 1
        self.steps_since_food += 1
        
        if self._is_dead(new_head):
            terminated = True
            return terminated, truncated, self._info("Collision")
        
        eating = new_head == self.food
        if not eating:
            tail = self.snake.pop()
            self.body.discard(tail)
        
        self.snake.appendleft(new_head)
        self.body.add(new_head)
        
        if eating:
            self.score += 1
            self.steps_since_food = 0
            if(len(self.snake) == self.h*self.w):
                self.food == None
                terminated = True
                return terminated, truncated, self._info("Win")
            self._spawn_food()
        
        truncated = self.steps_since_food > self.idle_factor * len(self.snake)
        terminated = False
        return terminated, truncated, self._info("Timeout" if truncated else None)

    # This renders the snake environment      
    def render(self) -> str:
        grid = [["." for _ in range(self.w)] for _ in range(self.h)]
        for x, y in list(self.snake)[1:]:
            grid[y][x] = "o"
        hx, hy = self.snake[0]
        grid[hy][hx] = "^>v<"[self.direction]
        if self.food is not None:
            fx, fy = self.food
            grid[fy][fx] = "*"
        border = "+" + "-" * (2*self.w+1) + "+"
        rows = ["| "+" ".join(r) + " |" for r in grid]
        return "\n".join([border, *rows, border, f"score={self.score} steps={self.steps}"])
    
    # internals
    
    @staticmethod
    def _next_cell(cell, direction):
        dx, dy = DIR_VEC[direction]
        return cell[0] + dx, cell[1] + dy
    
    def _is_dead(self, cell) ->  bool:
        x, y = cell
        if x < 0 or x >= self.w or y < 0 or y >= self.h:
            return True
        if cell not in self.body:
            return False
        return True
    
    def _spawn_food(self):
        empty = [(x, y) for y in range(self.h) for x in range(self.w) if (x, y) not in self.body]
        self.food = empty[self.rng.randint(len(empty))]
    
    def _info(self, reason):
        return {"score": self.score, "steps": self.steps, "reason": reason}
    
env = SnakeEnv(seed=42)
env.reset()

keys = {"w": STRAIGHT, "d": TURN_RIGHT, "a": TURN_LEFT}
while True:
    print(env.render())
    k = input("w/a/d> (q quits)").strip().lower()
    if k == 'q':
        break
    terminated, truncated, info = env.step(keys.get(k, STRAIGHT))
    if terminated or truncated:
        print(env.render(), f"\nGame Over: {info['reason']}, score {info['score']}")
        env.reset()