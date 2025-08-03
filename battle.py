import random

def simulate_battle(hero, enemy_army, enemy_name="Musuh"):
    print(f"⚔️ Bertempur melawan {enemy_name}!")
    hero_power = sum(hero.army.values())
    enemy_power = sum(enemy_army.values())

    # Spell aktif seperti Fireball
    if getattr(hero, "last_spell", None) == "Fireball":
        print("🔥 Spell Fireball aktif di awal pertempuran!")
        for unit in list(enemy_army.keys()):
            damage = random.randint(2, 5)
            enemy_army[unit] = max(0, enemy_army[unit] - damage)
            print(f"- {unit} musuh terkena {damage} damage!")
        enemy_power = sum(enemy_army.values())
        hero.last_spell = None

    print(f"⚔️ Kekuatan kamu: {hero_power}")
    print(f"👾 Kekuatan musuh: {enemy_power}")

    if hero_power >= enemy_power:
        print("🏆 Kamu menang!")
        drop_loot(hero)
    else:
        print("💀 Kamu kalah... (tapi permainan tetap lanjut)")

def drop_loot(hero):
    loot_items = ["Magic Scroll", "Mana Potion", "Gold Chest", "Minor Artifact"]
    loot = random.choice(loot_items)
    hero.inventory.append(loot)
    gold_bonus = random.randint(50, 150)
    hero.resources["gold"] += gold_bonus
    print(f"🎁 Loot diperoleh: {loot} dan {gold_bonus} gold!")
