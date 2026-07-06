class Cricket:
    def __init__(self, player, score):
        self.player = player
        self.score = score
    
    def info(self):
        print(f"Cricket Player: {self.player}, Score: {self.score}")

    def play(self):
        print("f {self.player} hits a six!")

    def get_score(self):
        return self.score

    def set_score(self, new_score):
        if new_score >= 0:
            self.score = new_score
            print(f"score updated to {self.score}")
        else:
            print("Invalid score. Score must be non-negative.")

class Football:
    def __init__(self, player, score):
        self.player = player
        self.score = score

    def info(self):
        print(f"Football Player: {self.player}, Score: {self.score}")

    def play(self):
        print(f"{self.player} scores a goal!")

    def get_score(self):
        return self.score
    
    def set_score(self, new_score):
        if new_score >= 0:
            self.score = new_score
            print(f"score updated to {self.score}")
        else:
            print("Invalid score. Score must be non-negative.")

cricket = Cricket("Smith", 87)
football = Football("Neymar", 3)

print (" ==== Sports Info ====")
for sport in (cricket, football):
    sport.info()
    sport.play()
    print()
print(" --- Direct change attempt ---")
cricket._score = 999
print(f"get_score() still shows: {cricket.get_score()}")
      
print("\n --- Updating scores ---")
cricket.set_score(100)
football.set_score(5)