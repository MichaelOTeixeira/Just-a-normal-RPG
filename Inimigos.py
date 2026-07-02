from raylib import *

class Skeleton:
    def __init__(self, hp, velocity, x, y, attack):
        self.hp = hp
        self.velocity = velocity
        self.x = x
        self.y = y
        self.attack= attack
        self.ativo = True

    def desenhar(self):
        DrawRectangle(int(self.x), int(self.y), 50, 50, GRAY)

InitWindow(800, 450, b"RPG")
SetTargetFPS(60)

inimigo1 = Skeleton(100, 2, 200, 200, 10)

while not WindowShouldClose():
    BeginDrawing()
    ClearBackground(RAYWHITE)
    
    inimigo1.desenhar()
    
    EndDrawing()

CloseWindow()