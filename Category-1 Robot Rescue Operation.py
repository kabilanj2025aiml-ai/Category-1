import random

SIZE = 8

class RescueAgent:

    def __init__(self):
        self.grid = [["." for _ in range(SIZE)] for _ in range(SIZE)]
        self.agent = [0, 0]
        self.base = [0, 0]
        self.charge = [7, 7]

        self.battery = 100
        self.score = 0
        self.memory = set()

        self.place_items()

    def place_items(self):

        self.grid[0][0] = "S"
        self.grid[7][7] = "C"

        count = 0
        while count < 5:
            r = random.randint(0,7)
            c = random.randint(0,7)
            if self.grid[r][c] == ".":
                self.grid[r][c] = "V"
                count += 1

        count = 0
        while count < 8:
            r = random.randint(0,7)
            c = random.randint(0,7)
            if self.grid[r][c] == ".":
                self.grid[r][c] = "F"
                count += 1

        count = 0
        while count < 8:
            r = random.randint(0,7)
            c = random.randint(0,7)
            if self.grid[r][c] == ".":
                self.grid[r][c] = "X"
                count += 1

    def display(self):

        print("\nBattery:", self.battery)
        print("Score:", self.score)

        for i in range(SIZE):
            for j in range(SIZE):
                if [i,j] == self.agent:
                    print("A", end=" ")
                else:
                    print(self.grid[i][j], end=" ")
            print()

    def victims_left(self):

        for row in self.grid:
            if "V" in row:
                return True
        return False

    def valid(self,r,c):

        if r<0 or c<0 or r>=SIZE or c>=SIZE:
            return False

        if self.grid[r][c] == "X":
            return False

        return True

    def neighbours(self):

        r,c = self.agent

        moves = []

        dirs = [(-1,0),(1,0),(0,-1),(0,1)]

        for dr,dc in dirs:

            nr = r + dr
            nc = c + dc

            if self.valid(nr,nc):
                moves.append((nr,nc))

        return moves

    def choose_move(self):

        r,c = self.agent

        if self.grid[r][c] == "V":
            print("Victim rescued!")
            self.grid[r][c] = "."
            self.score += 100

        if self.grid[r][c] == "F":
            print("Fire! Battery damaged.")
            self.battery -= 20
            self.score -= 20

        if self.battery <= 25:

            print("Battery Low -> Going to Charging Station")

            tr,tc = self.charge

        elif self.victims_left():

            best = None

            dist = 100

            for i in range(SIZE):
                for j in range(SIZE):
                    if self.grid[i][j]=="V":
                        d = abs(r-i)+abs(c-j)
                        if d<dist:
                            dist=d
                            best=(i,j)

            tr,tc = best

        else:

            print("Mission Finished -> Returning Base")

            tr,tc=self.base

        moves=self.neighbours()

        best=None
        bestscore=999

        for nr,nc in moves:

            if (nr,nc) in self.memory:
                penalty=3
            else:
                penalty=0

            utility=abs(tr-nr)+abs(tc-nc)+penalty

            if self.grid[nr][nc]=="F":
                utility+=5

            if utility<bestscore:
                bestscore=utility
                best=(nr,nc)

        if best:

            self.agent=[best[0],best[1]]
            self.memory.add(best)

            self.battery-=5
            self.score-=5

            if self.agent==self.charge:
                print("Charging...")
                self.battery=100
                self.score+=50

    def finished(self):

        if not self.victims_left() and self.agent==self.base:
            return True

        if self.battery<=0:
            return True

        return False

game=RescueAgent()

step=1

while True:

    print("\n==========================")
    print("STEP",step)
    print("==========================")

    game.display()

    if game.finished():
        break

    game.choose_move()

    step+=1

print("\n========== MISSION OVER ==========")

game.display()

if game.battery<=0:
    print("Agent failed (Battery Empty)")
else:
    print("All Victims Rescued Successfully!")

print("Final Score:",game.score)
