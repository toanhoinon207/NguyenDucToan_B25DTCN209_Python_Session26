# 1. for hero in team_heroes: hero.use_ultimate() sẽ không quan tâm hero là hệ gì. Nếu hero là Mage thì gọi Mage.use_ultimate(), ngược lại gọi Assassin.use_ultimate()
# 2. Lớp Hero chỉ là 1 class bình thường, Python không bắt buộc các lớp con phải ghi đè use_ultimate(). Khi hero là Assassin tại hero.use_ultimate() sẽ không tìm thấy Assassin.use_ultimate()
# Báo lỗi muộn khiến người chơi mất thời gian chờ, trận đấu bị hủy giữa chừng, khó debug vì lỗi xuất hiện rất xa nguyên nhân, tốn tài nguyên máy chủ.
# 3. Khi dùng ABC và @abstractmethod, nếu lớp Assassin vẫn không ghi đè thì lỗi văng ra lúc tạo Object Assasin() tức là lúc loading trận đấu
# 4. ABC giúp hệ thống: phát hiện lỗi sớm, ngăn đối tượng không hợp lệ tồn tại, giảm lỗi runtime, tăng tính ổn định của game.

from abc import ABC, abstractmethod

class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass

class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

print("--- LOADING TRẬN ĐẤU ---")
team_heroes = [Mage(), Assassin()] 
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
for hero in team_heroes:
    hero.use_ultimate()