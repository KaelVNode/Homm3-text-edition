import random

class Enemy:
    def __init__(self, name="AI Musuh", position=(0, 0)):
        self.name = name
        self.position = position
        self.army = self.generate_army()
        self.loot = self.generate_loot()

    def generate_army(self):
        unit_pool = ["Skeleton", "Zombie", "Orc", "Goblin"]
        army = {}
        for unit in random.sample(unit_pool, 2):
            army[unit] = random.randint(5, 12)
        return army

    def generate_loot(self):
        gold = random.randint(100, 500)
        possible_items = ["Artefak: Strength Amulet", "Potion of Mana", "Scroll: Fireball", "Ring of Speed"]
        items = random.sample(possible_items, k=random.randint(0, 2))
        return {"gold": gold, "items": items}

    def move_random(self):
        directions = ["utara", "selatan", "barat", "timur"]
        move = random.choice(directions)
        self.position = self._move(self.position, move)

    def _move(self, pos, direction):
        x, y = pos
        if direction == "utara":
            x = max(0, x - 1)
        elif direction == "selatan":
            x = min(9, x + 1)
        elif direction == "barat":
            y = max(0, y - 1)
        elif direction == "timur":
            y = min(9, y + 1)
        return (x, y)

    def show_army(self):
        print(f"\n👾 {self.name} menampakkan diri!")
        for unit, jumlah in self.army.items():
            print(f"- {unit}: {jumlah}")

    def drop_loot(self):
        print(f"🎉 Kamu mengalahkan {self.name} dan mendapatkan:")
        print(f"💰 {self.loot['gold']} gold")
        for item in self.loot["items"]:
            print(f"📦 {item}")
        return self.loot