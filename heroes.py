import random

class Hero:
    def __init__(self, name, faction, gold=1000):
        self.name = name
        self.faction = faction
        self.gold = gold
        self.army = {}
        self.resources = {
            "wood": 5,
            "stone": 5,
            "crystal": 1,
            "gold": gold
        }
        self.buildings = []
        self.inventory = []  # Menyimpan loot dari musuh seperti artefak atau item
        self.mana = 100       # Mana untuk menggunakan spell
        self.spells = ["Fireball"]  # Daftar spell yang dimiliki

    def show_army(self):
        print("⚔️ Pasukan:")
        for unit, jumlah in self.army.items():
            print(f"- {unit}: {jumlah}")

    def show_resources(self):
        print("💰 Resource:")
        for res, jumlah in self.resources.items():
            print(f"- {res.capitalize()}: {jumlah}")

    def show_inventory(self):
        if not self.inventory:
            print("🎒 Inventaris kosong.")
        else:
            print("🎒 Inventaris:")
            for item in self.inventory:
                print(f"- {item}")

    def show_spells(self):
        if not self.spells:
            print("🔮 Tidak memiliki spell.")
        else:
            print("🔮 Spell yang dimiliki:")
            for spell in self.spells:
                print(f"- {spell}")

    def cast_spell(self, spell_name, enemy_army):
        if spell_name not in self.spells:
            print("❌ Kamu tidak punya spell itu.")
            return False
        if self.mana < 20:
            print("💤 Mana tidak cukup!")
            return False

        if spell_name == "Fireball":
            print("🔥 Kamu melemparkan Fireball!")
            self.mana -= 20
            for unit in list(enemy_army.keys()):
                damage = random.randint(2, 5)
                enemy_army[unit] = max(0, enemy_army[unit] - damage)
                print(f"- {unit} terkena {damage} damage!")
            return True

        return False  # Spell tidak diketahui

class Enemy:
    def __init__(self, name, army, position=(4, 4)):
        self.name = name
        self.army = army
        self.position = position

    def move_randomly(self, world_size):
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        random.shuffle(directions)
        for dx, dy in directions:
            new_x = self.position[0] + dx
            new_y = self.position[1] + dy
            if 0 <= new_x < world_size and 0 <= new_y < world_size:
                self.position = (new_x, new_y)
                break

    def show_position(self):
        print(f"👾 {self.name} berada di posisi {self.position}")

    def show_army(self):
        print(f"👾 {self.name} memiliki pasukan:")
        for unit, jumlah in self.army.items():
            print(f"- {unit}: {jumlah}")

    def drop_loot(self):
        possible_loot = ["Health Potion", "Mana Potion", "Crystal Fragment", "Ancient Relic"]
        return random.choice(possible_loot)
