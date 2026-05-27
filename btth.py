# Khởi tạo dữ liệu thô ban đầu hệ thống cung cấp
branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] # Đơn vị: VNĐ
target_achieved = [True, True, False, True, False] # True: Đạt, False: Không đạt

while True:
    print("")
    print("+===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====+")
    print("|1. Hiển thị báo cáo doanh thu tổng hợp          |")
    print("|2. Thống kê chi nhánh Cao nhất / Thấp nhất      |")
    print("|3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu) |")
    print("|4. Thoát chương trình                           |")
    print("+================================================+")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    match choice:
        # CHỨC NĂNG 1: Hiển thị báo cáo doanh thu tổng hợp
        case "1":
            print("\n" + "="*60)
            print(f"{'STT':<5} | {'Tên Chi Nhánh':<25} | {'Doanh Thu (VNĐ)':<15} | {'Chỉ Tiêu'}")
            print("-"*60)
            
            for i, name in enumerate(branch_names): # Dùng enu để lấy cả giá trị đi cùng index
                # Chuẩn hóa hiển thị trạng thái đạt chỉ tiêu qua index i
                status = "Đạt" if target_achieved[i] else "Không Đạt"
                
                print(f"{i + 1:<5} | {name:<25} | {daily_revenues[i]:<15} | {status}")
                
            print("-"*60)
            total_revenue = sum(daily_revenues)
            print(f"TỔNG DOANH THU TOÀN HỆ THỐNG: {total_revenue} VNĐ")
            print("="*60)

        # CHỨC NĂNG 2: Thống kê chi nhánh Cao nhất / Thấp nhất
        case "2":
            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)
            
            max_index = daily_revenues.index(max_revenue)
            min_index = daily_revenues.index(min_revenue)
            
            max_branch = branch_names[max_index]
            min_branch = branch_names[min_index]
            
            print("\n===== THỐNG KÊ DOANH THU CAO / THẤP =====")
            print(f" -> Cao nhất: {max_branch} ({max_revenue} VNĐ)")
            print(f" -> Thấp nhất: {min_branch} ({min_revenue} VNĐ)")
            print("=========================================")

        # CHỨC NĂNG 3: Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
        case "3":
            failed_branches = []
            
            # Áp dụng enumerate() vào danh sách branch_names để vừa duyệt tên vừa lấy index check chỉ tiêu
            for i, name in enumerate(branch_names):
                if target_achieved[i] == False:
                    failed_branches.append(name)
            
            print("\n===== DANH SÁCH CƠ SỞ KÉM =====")
            print("Cấu trúc mảng báo cáo nhân sự:")
            print(failed_branches)
            print(f"Tổng số cơ sở chưa đạt chỉ tiêu: {len(failed_branches)}")
            print("===============================")

        # CHỨC NĂNG 4: Thoát chương trình
        case "4":
            print("\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break

        case _:
            print("\n[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")