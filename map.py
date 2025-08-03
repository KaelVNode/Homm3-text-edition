# map.py

def move_hero(position, direction):
    x, y = position
    direction = direction.lower()
    if direction == "utara":
        if y > 0:
            y -= 1
    elif direction == "selatan":
        if y < 9:
            y += 1
    elif direction == "timur":
        if x < 9:
            x += 1
    elif direction == "barat":
        if x > 0:
            x -= 1
    else:
        print("❌ Arah tidak dikenal.")
    return (x, y)

def describe_location(position, hero):
    print(f"📍 Kamu berada di petak {position}.")
    bonus = {"wood": 0, "stone": 0, "crystal": 0, "gold": 0}
    if position == (2, 2):
        print("🌲 Kamu menemukan hutan, mendapat 2 kayu!")
        bonus["wood"] += 2
    elif position == (5, 5):
        print("⛏️ Kamu menemukan tambang batu, mendapat 2 batu!")
        bonus["stone"] += 2
    elif position == (7, 7):
        print("💎 Kamu menemukan kristal, mendapat 1 kristal!")
        bonus["crystal"] += 1
    elif position == (1, 8):
        print("💰 Kamu menemukan peti emas! +100 gold!")
        bonus["gold"] += 100
    else:
        print("🌾 Daerah ini tampaknya kosong...")
    return bonus

def show_mini_map(hero_pos, enemy_positions):
    size = 10
    print("🗺️ Mini Map:")
    for y in range(size):
        row = ""
        for x in range(size):
            if (x, y) == hero_pos:
                row += "H "
            elif (x, y) in enemy_positions:
                row += "E "
            else:
                row += ". "
        print(row)
