# main.py
from heroes import Hero, Enemy
from faction import factions
from city import show_buildings, build_structure, recruit_units
from battle import simulate_battle
from map import move_hero, describe_location, show_mini_map
import json
import random

def choose_faction():
    print("Pilih faksi:")
    for i, faksi in enumerate(factions.keys(), 1):
        print(f"{i}. {faksi}")
    pilihan = input("Masukkan nomor faksi: ")
    faksi_list = list(factions.keys())
    try:
        faksi = faksi_list[int(pilihan) - 1]
    except:
        print("Pilihan tidak valid.")
        return choose_faction()
    return faksi

def save_hero(hero):
    data = {
        "name": hero.name,
        "faction": hero.faction,
        "resources": hero.resources,
        "army": hero.army,
        "day": hero.day,
        "position": hero.position,
        "mana": hero.mana,
        "inventory": hero.inventory,
        "spells": hero.spells
    }
    with open("savegame.json", "w") as f:
        json.dump(data, f)
    print("💾 Game disimpan!")

def load_hero(Hero):
    try:
        with open("savegame.json") as f:
            data = json.load(f)
        hero = Hero(data["name"], data["faction"])
        hero.resources = data["resources"]
        hero.army = data["army"]
        hero.day = data.get("day", 1)
        hero.position = tuple(data.get("position", (0, 0)))
        hero.mana = data.get("mana", 100)
        hero.inventory = data.get("inventory", [])
        hero.spells = data.get("spells", ["Fireball"])
        print("🔄 Game dimuat!")
        return hero
    except Exception as e:
        print(f"❌ Gagal memuat game: {e}")
        return None

def cast_spell(hero):
    print("📜 Pilih spell:")
    print("1. Fireball (20 mana)")
    if hero.mana < 20:
        print("⚠️ Mana tidak cukup.")
        return
    spell = input("Pilihan: ")
    if spell == "1":
        hero.mana -= 20
        hero.last_spell = "Fireball"
        print("🔥 Fireball disiapkan untuk pertempuran berikutnya!")

def show_main_menu(hero, enemies):
    while True:
        print(f"\n📅 Hari ke-{hero.day}")
        print("🏰 Apa yang ingin kamu lakukan?")
        print("1. Lihat bangunan")
        print("2. Bangun struktur")
        print("3. Rekrut pasukan")
        print("4. Lihat pasukan")
        print("5. Lihat resource")
        print("6. Jelajahi Peta")
        print("7. Gunakan Sihir")
        print("8. Lihat Inventaris")
        print("9. Simpan Game")
        print("0. Keluar")

        pilihan = input("Pilihanmu: ")

        if pilihan == "1":
            show_buildings(hero)
        elif pilihan == "2":
            build_structure(hero)
        elif pilihan == "3":
            recruit_units(hero)
        elif pilihan == "4":
            hero.show_army()
        elif pilihan == "5":
            hero.show_resources()
        elif pilihan == "6":
            arah = input("Arah? (utara/selatan/timur/barat): ")
            new_pos = move_hero(hero.position, arah)
            if new_pos != hero.position:
                hero.position = new_pos
                hero.day += 1
                hasil = describe_location(new_pos, hero)
                for res, val in hasil.items():
                    hero.resources[res] += val

                for enemy in enemies:
                    enemy.move_randomly(10)
                    if enemy.position == hero.position:
                        enemy.show_position()
                        simulate_battle(hero, enemy.army, enemy_name=enemy.name)

                show_mini_map(hero.position, [e.position for e in enemies])
        elif pilihan == "7":
            cast_spell(hero)
        elif pilihan == "8":
            hero.show_inventory()
        elif pilihan == "9":
            save_hero(hero)
        elif pilihan == "0":
            print("👋 Keluar dari game.")
            break
        else:
            print("❌ Pilihan tidak valid.")

def main():
    print("🧙 Selamat datang di HOMM III - Teks")
    print("1. Game Baru\n2. Lanjut dari Save")
    mode = input("Pilih: ")

    if mode == "2":
        hero = load_hero(Hero)
        if not hero:
            return
    else:
        faksi = choose_faction()
        data = factions[faksi]
        hero = Hero(name=data["hero_name"], faction=faksi)
        hero.army = data["units"]
        hero.position = (0, 0)
        hero.day = 1

    enemies = [Enemy(name=f"AI #{i+1}", army={"Imp": random.randint(3, 6)}, position=(random.randint(0, 9), random.randint(0, 9))) for i in range(2)]
    show_main_menu(hero, enemies)

if __name__ == "__main__":
    main()
