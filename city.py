# city.py

def show_buildings(hero):
    print("🏰 Bangunan yang dimiliki:")
    if not hero.buildings:
        print("- Belum ada bangunan.")
    else:
        for b in hero.buildings:
            print(f"- {b}")

def build_structure(hero):
    print("🏗️ Bangun apa?")
    pilihan = input("1. Barracks (50 wood, 100 gold)\nPilihan: ")
    if pilihan == "1":
        if hero.resources["wood"] >= 50 and hero.resources["gold"] >= 100:
            hero.resources["wood"] -= 50
            hero.resources["gold"] -= 100
            hero.buildings.append("Barracks")
            print("✅ Barracks dibangun!")
        else:
            print("❌ Resource tidak cukup.")

def recruit_units(hero):
    if "Barracks" not in hero.buildings:
        print("❌ Kamu butuh membangun Barracks dulu.")
        return
    print("👥 Rekrut Swordsman (100 gold per unit)")
    jumlah = input("Jumlah: ")
    try:
        jumlah = int(jumlah)
        biaya = 100 * jumlah
        if hero.resources["gold"] >= biaya:
            hero.resources["gold"] -= biaya
            hero.army["Swordsman"] = hero.army.get("Swordsman", 0) + jumlah
            print(f"✅ {jumlah} Swordsman direkrut!")
        else:
            print("❌ Emas tidak cukup.")
    except:
        print("❌ Masukkan angka yang valid.")
