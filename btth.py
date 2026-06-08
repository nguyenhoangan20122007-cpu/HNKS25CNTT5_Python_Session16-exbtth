blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

def find_blood_index(bag_id, inventory):
    for index, bag in enumerate(inventory):
        if bag.startswith(bag_id + "-"):
            return index
    return -1

def display_inventory(inventory):
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return
        
    print("\n--- DANH SÁCH KHO MÁU ---")
    print(f"{'Mã Túi':<7}| {'Người Hiến':<17}| {'Nhóm Máu':<9}| {'Thể Tích':<9}| Ngày Hết Hạn")
    print("-" * 62)
    
    total_volume = 0
    for bag in inventory:
        infor = bag.split("-")
        
        bag_id = infor[0] 
        name = infor[1]  
        expiry = infor[-1] 
        volume = infor[-2]
        

        blood_type = "-".join(infor[2:-2]) 
        
        total_volume += int(volume)
        print(f"{bag_id:<7}| {name:<17}| {blood_type:<9}| {volume + ' ml':<9}| {expiry}")
        
    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")

def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    bag_id = input("Nhập mã túi máu mới: ").strip().upper()
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    if find_blood_index(bag_id, inventory) != -1:
        print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
        return
        
    name = input("Nhập tên người hiến: ").strip().title()
    if not name:
        print("\nLỗi: Tên người hiến không được để trống!")
        return
        
    blood_type = input("Nhập nhóm máu: ").strip().upper()
    
    volume_str = input("Nhập thể tích (ml): ").strip()
    if not volume_str.isdigit() or int(volume_str) <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return
        
    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()
    
    new_bag = f"{bag_id}-{name}-{blood_type}-{volume_str}-{expiry}"
    inventory.append(new_bag)
    
    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")

def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    index = find_blood_index(bag_id, inventory)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return
        
    new_expiry = input("Nhập ngày hết hạn mới: ").strip()
    
    
    base_info, old_expiry = inventory[index].rsplit("-", 1)
    
    
    inventory[index] = f"{base_info}-{new_expiry}"
    
    print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")

def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    index = find_blood_index(bag_id, inventory)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return
        
    inventory.pop(index)
    print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_inventory(blood_inventory)
        elif choice == '2':
            add_blood_bag(blood_inventory)
        elif choice == '3':
            update_expiry(blood_inventory)
        elif choice == '4':
            remove_blood_bag(blood_inventory)
        elif choice == '5':
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()