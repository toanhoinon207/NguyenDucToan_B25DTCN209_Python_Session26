# 1. Trong lớp cha có các thuộc tính name, hp, attack_power nhưng lớp Warrior lại chưa được gọi, thiếu cú pháp super().__init__(name, hp, attack_power)
# 2. Nếu không dùng super() có thể gọi trực tiếp hàm khởi tạo của lớp cha: Character.__init__(self, name, hp, attack_power)
# 3. Vì Python không tự biết: So sánh theo HP, Attack, Armor hay tổng sức mạnh
# 4. Cần khai báo thêm Magic Method def __gt__(self, other)

class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor
    
    def __gt__(self, other):
        if isinstance(other, Warrior):
            return self.get_total_power() > other.get_total_power()
        return NotImplemented

w1 = Warrior("Arthur", 1000, 150, 50)  # Sức mạnh tổng: 200
w2 = Warrior("Lancelot", 900, 180, 10) # Sức mạnh tổng: 190
print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")