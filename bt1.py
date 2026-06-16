class BankAccount:
    transaction_fee = 2000
    bank_name = "Vietcombank"
    def __init__(self,account_number ,account_name,balance):
        self.account_number = account_number
        self.account_name = account_name
        self.__balance = balance
        pass
    @property
    def balance(self):
        return self.__balance
    @property
    def account_name(self):
        return self._account_name
    @account_name.setter
    def account_name(self,value):
        self._account_name = value.strip().upper()

    @staticmethod
    def validate_account_number(account_number):
        if account_number.isdigit() and len(account_number)==10:
            return True
        else:
            return False
    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee
    def deposit(self,amount):
        self.__balance+=amount
    def withdraw(self,amount):
        minus_amount = amount+self.transaction_fee
        if minus_amount > self.__balance:
            print("Số dư không đủ")
        else:
            self.__balance-=minus_amount
    
    def display_info(self):
        print(f"Tên ngân hàng : {self.bank_name}\n"
              f"Số TK: {self.account_number}\n"
              f"Tên chủ TK: {self.account_name}\n"
              f"Số dư hiện tại: {self.__balance}"
              )


current_account = []

def create_new_account(list):
    print("--- MỞ TÀI KHOẢN MỚI ---")
    while True:
        found = False
        new_id = input("Nhập số tài khoản 10 chữ số: ").strip()
        if new_id == "":
            print("Số tài khoản cần phải là số nguyên và chứa 10 chữ số")
        else:
            result = BankAccount.validate_account_number(new_id)
            if not result:
                print("Số tài khoản cần phải là số nguyên và chứa 10 chữ số")
            else:
                for i in list:
                    if i.account_number == new_id:
                        found = True
                        print("Mã tài khoản này đã tồn tại")
                if not found:
                    break

    while True:
        new_name = input("Nhập tên chủ tài khoản: ").strip().upper()
        if new_name =="":
            print("Không để trống tên tài khoản")
        else:
            break
    list.append(
        BankAccount(new_id,new_name,0)
    )
    print("Mở tài khoản thành công!\n"
          f"Số tài khoản: {new_id}\n"
          f"Tên chủ tài khoản: {new_name}"
          )

def display_current(list):
    if len(list) == 0:
        print("""Hệ thống chưa có thông tin tài khoản
Vui lòng mở tài khoản ở Chức năng 1 trước.""")
    else:
        print("--- THÔNG TIN TÀI KHOẢN ---")
        for i in list:
            print(f"Ngân hàng: {i.bank_name}\n"
                  f"Số tài khoản: {i.account_number}\n"
                  f"Tên chủ tài khoản: {i.account_name}\n"
                  f"Số dư hiện tại: {i.balance:,} VND\n"
                  f"Phí giao dịch: {i.transaction_fee:,} VND "
                  )
def depo_or_withdraw(list):
    if len(list) == 0:
        print("""Hệ thống chưa có thông tin tài khoản
Vui lòng mở tài khoản ở Chức năng 1 trước.""")
    else:
        while True:
            try:
                choice = int(input("""--- GIAO DỊCH NẠP / RÚT TIỀN ---
1. Nạp tiền
2. Rút tiền
3. Về menu chính
Chọn loại giao dịch (1-3): """))
            except ValueError:
                print("Lựa chọn không hợp lệ, chỉ chọn 1 - 3")        
            else:
                match choice:
                    case 1:
                        while True:
                            found = False
                            new_id = input("Nhập số tài khoản 10 chữ số: ").strip()
                            if new_id == "":
                                print("Số tài khoản cần phải là số nguyên và chứa 10 chữ số")
                            else:
                                result = BankAccount.validate_account_number(new_id)
                                if not result:
                                    print("Số tài khoản cần phải là số nguyên và chứa 10 chữ số")
                                else:
                                    for i in list:
                                        if i.account_number == new_id:
                                            found = True
                                            while True:
                                                try:
                                                    amount = int(input("Nhập số tiền giao dịch: "))
                                                except ValueError:
                                                    print("Số tiền giao dịch cần phải là một số nguyên dương")
                                                else:
                                                    if amount <=0:
                                                        print("Số tiền giao dịch cần phải là một số nguyên dương")
                                                    else:
                                                        i.deposit(amount)
                                                        print(f"Nạp tiền thành công: + {amount:,} VND\n"
                                                            f"Số dư mới: {i.balance:,} VND"
                                                            )
                                                        break
                                    if not found:
                                        print("Mã tài khoản không tồn tại")
                                    else:
                                        break
                    case 2:
                        while True:
                            found = False
                            new_id = input("Nhập số tài khoản 10 chữ số: ").strip()
                            if new_id == "":
                                print("Số tài khoản cần phải là số nguyên và chứa 10 chữ số")
                            else:
                                result = BankAccount.validate_account_number(new_id)
                                if not result:
                                    print("Số tài khoản cần phải là số nguyên và chứa 10 chữ số")
                                else:
                                    for i in list:
                                        if i.account_number == new_id:
                                            found = True
                                            while True:
                                                try:
                                                    amount = int(input("Nhập số tiền giao dịch: "))
                                                except ValueError:
                                                    print("Số tiền giao dịch cần phải là một số nguyên dương")
                                                else:
                                                    if amount <=0:
                                                        print("Số tiền giao dịch cần phải là một số nguyên dương")
                                                    else:
                                                        i.withdraw(amount)
                                                        print(f"Rút tiền thành công:: - {amount:,} VND\n"
                                                            f"Phí giao dịch: {i.transaction_fee:,} VND\n"
                                                            f"Số dư mới: {i.balance:,} VND"
                                                            )
                                                        break
                                    if not found:
                                        print("Mã tài khoản không tồn tại")
                                    else:
                                        break
                    case 3:
                        print("Về menu chính")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ, chỉ chọn 1 - 3")

def change_name(list):
    if len(list) == 0:
        print("""Hệ thống chưa có thông tin tài khoản
Vui lòng mở tài khoản ở Chức năng 1 trước.""")
    else:
        print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
        while True:
            found = False
            new_id = input("Nhập số tài khoản 10 chữ số: ").strip()
            if new_id == "":
                print("Số tài khoản cần phải là số nguyên và chứa 10 chữ số")
            else:
                result = BankAccount.validate_account_number(new_id)
                if not result:
                    print("Số tài khoản cần phải là số nguyên và chứa 10 chữ số")
                else:
                    for i in list:
                        if i.account_number == new_id:
                            found = True
                            while True:
                                new_name = input("Nhập tên chủ tài khoản: ").strip().upper()
                                if new_name =="":
                                    print("Không để trống tên tài khoản")
                                else:
                                    i.account_name = new_name
                                    print(f"Cập nhật thành công. Tên mới: {i.account_name}")
                                    break
                    if not found:
                        print("Mã tài khoản không tồn tại")
                    else:
                        break

def update_fee(list):
    print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---\n"
          f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND"
          )
    while True:
        try:
            new_fee = int(input("Nhập phí giao dịch mới:  "))
        except ValueError:
            print("Phí giao dịch cần phải là một số nguyên dương")
        else:
            if new_fee<=0:
                print("Phí giao dịch cần phải là một số nguyên dương")
            else:
                BankAccount.update_transaction_fee(new_fee)
                break
    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")

while True:
    try:
        decision = int(input("""===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
Chọn chức năng (1-6):  """))
    except ValueError:
        print("Lựa chọn không hợp lệ, chỉ chọn 1 - 6")
    else:
        match decision:
            case 1:
                create_new_account(current_account)
            case 2:
                display_current(current_account)
            case 3:
                depo_or_withdraw(current_account)
            case 4:
                change_name(current_account)
            case 5:
                update_fee(current_account)
            case 6:
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ, chỉ chọn 1 - 6")



'''
Cách giải quyết các bẫy dữ liệu:
Bẫy 1 — Số tiền giao dịch không hợp lệ Trong các hàm nạp/rút tiền, nếu người dùng nhập số tiền <= 0, hệ thống phải từ chối và in ra: "Số tiền giao dịch phải lớn hơn 0".
    sử dụng if-else để kiểm tra sau khi dùng try-except value error để validate rỗng và chữ

Bẫy 2 — Số dư không đủ Khi rút tiền, nếu __balance < (amount + transaction_fee), phương thức withdraw() phải từ chối và in ra: "Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch".
    sử dụng if-else để so sánh hai giá trị, nếu hợp lệ, cho trừ tiền, nnếukhoong thông báo lỗi 
Bẫy 3 — Tên tài khoản rỗng Trong setter của account_name, nếu chuỗi rỗng hoặc chỉ chứa khoảng trắng, hệ thống bỏ qua không cập nhật và báo lỗi: "Tên tài khoản không được để trống".
    sử dụng strip và if-else để so sánh với chuỗi rỗng "" để kiểm tra, nnếukhoong hợp lệ, thông báo lỗi 
Bẫy 4 — Thao tác khi chưa có đối tượng Nếu người dùng chọn các chức năng từ 2 đến 4 mà chưa tạo tài khoản ở Chức năng 1, chương trình không được sập mà phải báo lỗi nhắc nhở: "Hệ thống chưa có thông tin tài khoản".
    sử dụng len để biết được độ dài của list hiện tại, nếu bằng 0 thì tức là đang rỗng 
'''