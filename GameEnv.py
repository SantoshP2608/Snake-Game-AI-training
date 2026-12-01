class SnakeEnv:
    def __init__(self, width: int = 10, height: int = 10):
        self.w, self.h = width, height
        
    def render(self) -> str:
        grid = [["." for _ in range(self.w)] for _ in range(self.h)]
        border = "+" + "-" * (2*self.w+1) + "+"
        rows = ["| "+" ".join(r) + " |" for r in grid]
        return "\n".join([border, *rows, border])
    
env = SnakeEnv()
print(env.render())