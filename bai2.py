saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("=" * 80)
    print("HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK".center(80))
    print("=" * 80)
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    print("=" * 80)

    choice = input("Mời bạn chọn chức năng (1-7): ")

    if choice == "1":
        if len(saving_accounts) == 0:
            print("Danh sách sổ tiết kiệm hiện đang trống")

        else:
            print("\nDanh sách sổ tiết kiệm:")

            for index, value in enumerate(saving_accounts):
                print(
                    f"{index + 1}. Mã sổ: {value['account_id']} | "
                    f"Khách hàng: {value['customer_name']} | "
                    f"Số tiền gửi: {value['balance']} | "
                    f"Kỳ hạn: {value['term_months']} tháng | "
                    f"Lãi suất: {value['interest_rate']}%/năm | "
                    f"Trạng thái: {value['status']}"
                )

    elif choice == "2":
        acc_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
        customer_name = input("Nhập tên khách hàng: ").strip()

        if customer_name == "":
            print("Tên khách hàng không được để trống")
            continue

        if_dup = False

        for i in range(len(saving_accounts)):
            if saving_accounts[i]["account_id"] == acc_id:
                if_dup = True
                print("Mã sổ tiết kiệm đã tồn tại!")
                break

        if if_dup == True:
            continue

        while True:
            balance = input("Nhập số tiền gửi: ").strip()

            if balance.isdigit():
                balance = int(balance)

                if balance > 0:
                    break

                else:
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

            else:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

        while True:
            term_months = input("Nhập kỳ hạn gửi theo tháng: ").strip()

            if term_months.isdigit():
                term_months = int(term_months)

                if term_months > 0:
                    break

                else:
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

            else:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

        while True:
            interest_rate = input("Nhập lãi suất năm: ").strip()

            if interest_rate.replace(".", "", 1).isdigit():
                interest_rate = float(interest_rate)

                if interest_rate > 0:
                    break

                else:
                    print("Lãi suất không hợp lệ!")

            else:
                print("Lãi suất không hợp lệ!")

        new_account = {
            "account_id": acc_id,
            "customer_name": customer_name,
            "balance": balance,
            "term_months": term_months,
            "interest_rate": interest_rate,
            "status": "active"
        }

        saving_accounts.append(new_account)
        print("Mở sổ tiết kiệm mới thành công!")

    elif choice == "3":
        old_acc_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()

        check_id = False

        for i in range(len(saving_accounts)):
            if saving_accounts[i]["account_id"] == old_acc_id:
                check_id = True

                if saving_accounts[i]["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    break

                new_customer_name = input("Nhập tên khách hàng mới: ").strip()

                if new_customer_name == "":
                    print("Tên khách hàng không được để trống")
                    break

                while True:
                    new_balance = input("Nhập số tiền gửi mới: ").strip()

                    if new_balance.isdigit():
                        new_balance = int(new_balance)

                        if new_balance > 0:
                            break

                        else:
                            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

                    else:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

                while True:
                    new_term_months = input("Nhập kỳ hạn mới theo tháng: ").strip()

                    if new_term_months.isdigit():
                        new_term_months = int(new_term_months)

                        if new_term_months > 0:
                            break

                        else:
                            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

                    else:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

                while True:
                    new_interest_rate = input("Nhập lãi suất năm mới: ").strip()

                    if new_interest_rate.replace(".", "", 1).isdigit():
                        new_interest_rate = float(new_interest_rate)

                        if new_interest_rate > 0:
                            break

                        else:
                            print("Lãi suất không hợp lệ!")

                    else:
                        print("Lãi suất không hợp lệ!")

                saving_accounts[i]["customer_name"] = new_customer_name
                saving_accounts[i]["balance"] = new_balance
                saving_accounts[i]["term_months"] = new_term_months
                saving_accounts[i]["interest_rate"] = new_interest_rate

                print("Cập nhật sổ tiết kiệm thành công!")
                break

        if check_id == False:
            print("Không tìm thấy mã sổ tiết kiệm")

    elif choice == "4":
        close_acc_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()

        check_id = False

        for i in range(len(saving_accounts)):
            if saving_accounts[i]["account_id"] == close_acc_id:
                check_id = True
                saving_accounts[i]["status"] = "closed"
                print("Tất toán sổ tiết kiệm thành công!")
                break

        if check_id == False:
            print("Không tìm thấy mã sổ tiết kiệm")

    elif choice == "5":
        acc_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()

        check_id = False

        for i in range(len(saving_accounts)):
            if saving_accounts[i]["account_id"] == acc_id:
                check_id = True

                if saving_accounts[i]["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    break

                interest_money = (
                    saving_accounts[i]["balance"]
                    * saving_accounts[i]["interest_rate"]
                    / 100
                    * saving_accounts[i]["term_months"]
                    / 12
                )
                total_money = saving_accounts[i]["balance"] + interest_money

                print("Tiền lãi dự kiến:", interest_money)
                print("Tổng tiền nhận khi đến hạn:", total_money)
                break

        if check_id == False:
            print("Không tìm thấy mã sổ tiết kiệm")

    elif choice == "6":
        acc_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()

        check_id = False

        for i in range(len(saving_accounts)):
            if saving_accounts[i]["account_id"] == acc_id:
                check_id = True

                if saving_accounts[i]["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    break

                while True:
                    real_months = input("Nhập số tháng thực gửi: ").strip()

                    if real_months.isdigit():
                        real_months = int(real_months)

                        if real_months > 0:
                            break

                        else:
                            print("Số tháng thực gửi không hợp lệ!")

                    else:
                        print("Số tháng thực gửi không hợp lệ!")

                if real_months < saving_accounts[i]["term_months"]:
                    use_interest_rate = 0.5
                    print("Khách hàng rút trước hạn")

                else:
                    use_interest_rate = saving_accounts[i]["interest_rate"]
                    print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")

                real_interest_money = (
                    saving_accounts[i]["balance"]
                    * use_interest_rate
                    / 100
                    * real_months
                    / 12
                )
                real_total_money = saving_accounts[i]["balance"] + real_interest_money

                print("Tiền lãi thực nhận:", real_interest_money)
                print("Tổng tiền thực nhận:", real_total_money)
                break

        if check_id == False:
            print("Không tìm thấy mã sổ tiết kiệm")

    elif choice == "7":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
