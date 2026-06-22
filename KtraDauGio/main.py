from abc import ABC, abstractmethod
class BaseCharacter(ABC):
    def __init__(self, base_hp):
        self.__base_hp = base_hp
    @property
    def base_hp(self):
        return self.__base_hp
    @abstractmethod
    def attack_enemy(self):
        pass
    def __add__(self, other):
        return self.base_hp + other.base_hp

class MagicalStance:
    def attack_enemy(self):
        return 150.0

class Warrior(BaseCharacter):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp)
        self.strength = strength
    def attack_enemy(self):
        return self.strength * 2.5

class Spellblade(Warrior, MagicalStance):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp, strength)
    def attack_enemy(self):
        return Warrior.attack_enemy(self) + MagicalStance.attack_enemy(self)

class VolcanoZone:
    def activate_buff(self, character):
        print("Xac thuc moi truong tran dau thanh cong")
        print("Suc nong dung nham kich hoat! Gia tang +20% sat thuong cho Warrior")

def apply_battleground_effect(environment, character):
    environment.activate_buff(character)

current_hero = None
while True:
    print("\n===== MENU =====")
    print("1. Khoi tao Spellblade")
    print("2. Giao tranh")
    print("3. Thoat")
    choice = int(input("Chon chuc nang (1-3): "))
    match choice:
        case 1:
            print("KHOI TAO MA KIEM SI SPELLBLADE")
            hp = int(input("Nhap luong mau co ban: "))
            strength = int(input("Nhap chi so suc manh: "))
            current_hero = Spellblade(hp, strength)
            print("Khoi tao nhan vat Spellblade thanh cong")
            print(f"Tong HP tich luy khi gop doi hinh: {current_hero + current_hero}")
        case 2:
            if current_hero is None:
                print("Chua khoi tao nhan vat!")
            else:
                print("THIET KE GIAO TRANH & DUCK TYPING")
                print(f"Spellblade vung kiem ma thuat gay tong sat thuong: {current_hero.attack_enemy()} DMG")
                zone = VolcanoZone()
                apply_battleground_effect(zone, current_hero)
        case 3:
            print("Tam biet!")
            break
        case _:
            print("Lua chon khong hop le!")