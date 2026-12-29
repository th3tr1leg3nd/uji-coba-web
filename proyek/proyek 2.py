import random

print("================================")
print("       RPG PETUALANGAN")
print("================================")

nama = input("Nama karakter: ")

# ==============================
# DATA PEMAIN
# ==============================

hp_pemain = 100
max_hp_pemain = 100
attack_pemain = 20

# ==============================
# DATA MUSUH
# ==============================

hp_musuh = 150
max_hp_musuh = 150
attack_musuh = 15

print("\n================================")
print("Selamat datang,", nama)
print("================================")

print("❤️ HP kamu:", hp_pemain)
print("⚔️ Attack kamu:", attack_pemain)

print("\n👹 GOBLIN MUNCUL!")
print("❤️ HP Goblin:", hp_musuh)
print("⚔️ Attack Goblin:", attack_musuh)

# ==============================
# PERTARUNGAN
# ==============================

while hp_pemain > 0 and hp_musuh > 0:

    print("\n================================")
    print("HP", nama, ":", hp_pemain, "/", max_hp_pemain)
    print("HP Goblin :", hp_musuh, "/", max_hp_musuh)
    print("================================")

    print("1. ⚔️ Serang")
    print("2. 💥 Heavy Attack")
    print("3. 🧪 Heal")
    print("4. 🏃 Kabur")

    pilihan = input("Pilih aksi: ")

    # ==============================
    # SERANG BIASA
    # ==============================

    if pilihan == "1":

        damage = attack_pemain

        # 20% kemungkinan critical
        critical = random.randint(1, 100)

        if critical <= 20:
            damage = damage * 2
            print("\n🔥 CRITICAL HIT!")

        hp_musuh = hp_musuh - damage

        print("⚔️ Kamu memberikan", damage, "damage!")

    # ==============================
    # HEAVY ATTACK
    # ==============================

    elif pilihan == "2":

        kesempatan = random.randint(1, 100)

        if kesempatan <= 70:

            damage = 35
            hp_musuh = hp_musuh - damage

            print("\n💥 HEAVY ATTACK BERHASIL!")
            print("Damage:", damage)

        else:

            print("\n💨 Heavy Attack gagal!")

    # ==============================
    # HEAL
    # ==============================

    elif pilihan == "3":

        heal = 25

        hp_pemain = hp_pemain + heal

        if hp_pemain > max_hp_pemain:
            hp_pemain = max_hp_pemain

        print("\n🧪 Kamu memulihkan", heal, "HP!")

    # ==============================
    # KABUR
    # ==============================

    elif pilihan == "4":

        print("\n🏃 Kamu kabur dari pertarungan!")
        break

    else:

        print("\n❌ Pilihan tidak tersedia!")
        continue

    # ==============================
    # CEK MUSUH MATI
    # ==============================

    if hp_musuh <= 0:

        print("\n================================")
        print("🔥 GOBLIN KALAH!")
        print("🏆 KAMU MENANG!")
        print("================================")

        break

    # ==============================
    # GILIRAN MUSUH
    # ==============================

    aksi_musuh = random.randint(1, 100)

    if aksi_musuh <= 60:

        # Serangan biasa
        damage_musuh = attack_musuh

        print("\n👹 Goblin menyerang!")

    elif aksi_musuh <= 85:

        # Heavy attack
        damage_musuh = 30

        print("\n💀 GOBLIN MENGGUNAKAN HEAVY ATTACK!")

    else:

        # Critical attack
        damage_musuh = attack_musuh * 2

        print("\n☠️ GOBLIN CRITICAL HIT!")

    hp_pemain = hp_pemain - damage_musuh

    print("Kamu menerima", damage_musuh, "damage!")

    # ==============================
    # CEK PEMAIN MATI
    # ==============================

    if hp_pemain <= 0:

        print("\n================================")
        print("💀 KAMU KALAH!")
        print("Goblin terlalu kuat!")
        print("================================")

print("\n===== GAME SELESAI =====")

