class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self._account_name = ""
        self.account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, new_name):
        cleaned_name = " ".join(new_name.strip().split())
        if cleaned_name == "":
            print("Tên tài khoản không được để trống")
            return
        self._account_name = cleaned_name.upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        total_amount = amount + BankAccount.transaction_fee
        if self.__balance < total_amount:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return False
        self.__balance -= total_amount
        return True

    def display_info(self):
        print(f'''
--- THÔNG TIN TÀI KHOẢN ---
Ngân hàng: {BankAccount.bank_name}
Số tài khoản: {self.account_number}
Tên chủ tài khoản: {self.account_name}
Số dư hiện tại: {self.balance:,} VND
Phí giao dịch: {BankAccount.transaction_fee:,} VND''')
current_account = None

def create_account():
    global current_account
    print('--- MỞ TÀI KHOẢN MỚI ---')
    while True:
        account_number = input("Nhập số tài khoản 10 chữ số: ")
        if BankAccount.validate_account_number(account_number):
            break
        print('''
Số tài khoản không hợp lệ!
Số tài khoản phải gồm đúng 10 chữ số.''')
    account_name = input("Nhập tên chủ tài khoản: ")
    current_account = BankAccount(account_number, account_name)

    print(f'''
Mở tài khoản thành công!
Số tài khoản: {current_account.account_number}
Tên chủ tài khoản: {current_account.account_name}''')

def show_account_info():
    if current_account is None:
        print('''
Hệ thống chưa có thông tin tài khoản
Vui lòng mở tài khoản ở Chức năng 1 trước.''')
        return
    current_account.display_info()

def transaction_menu():
    if current_account is None:
        print('''
Hệ thống chưa có thông tin tài khoản
Vui lòng mở tài khoản ở Chức năng 1 trước.''')
        return
    print('''
--- GIAO DỊCH NẠP / RÚT TIỀN ---
1. Nạp tiền
2. Rút tiền''')
    transaction_choice = input("Chọn loại giao dịch (1-2): ")
    try:
        amount = int(input("Nhập số tiền giao dịch: "))
        if transaction_choice == "1":
            if current_account.deposit(amount):
                print(f'''
Nạp tiền thành công: +{amount:,} VND
Số dư mới: {current_account.balance:,} VND''')
        elif transaction_choice == "2":
            if current_account.withdraw(amount):
                print(f'''
Rút tiền thành công: -{amount:,} VND
Phí giao dịch: {BankAccount.transaction_fee:,} VND
Số dư mới: {current_account.balance:,} VND''')
            else:
                print(f'Số dư mới: {current_account.balance:,} VND')
        else:
            print("Lựa chọn giao dịch không hợp lệ")
    except ValueError:
        print("Số tiền phải là số nguyên hợp lệ")

def update_account_name():
    if current_account is None:
        print('''
Hệ thống chưa có thông tin tài khoản
Vui lòng mở tài khoản ở Chức năng 1 trước.''')
        return
    print('--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---')
    old_name = current_account.account_name
    new_name = input("Nhập tên mới: ")
    current_account.account_name = new_name
    if old_name != current_account.account_name:
        print(f'''
Cập nhật thành công!
Tên mới: {current_account.account_name}''')


def update_fee():
    print(f'''
--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---
Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND''')
    try:
        new_fee = int(input("Nhập phí giao dịch mới: "))
        if new_fee < 0:
            print(f'''
Phí giao dịch không được âm
Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND''')
            return
        BankAccount.update_transaction_fee(new_fee)
        print(f'Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.transaction_fee:,} VND')
    except ValueError:
        print("Phí giao dịch phải là số nguyên")
while True:
    choice = input('''
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
Chọn chức năng (1-6): ''')
    match choice:
        case "1":
            create_account()

        case "2":
            show_account_info()

        case "3":
            transaction_menu()

        case "4":
            update_account_name()

        case "5":
            update_fee()

        case "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break

        case _:
            print("Lựa chọn không hợp lệ")


# bank_name: Tên ngân hàng dùng chung cho tất cả tài khoản
# transaction_fee: Phí giao dịch mặc định dùng chung cho toàn hệ thống
# account_number: Lưu số tài khoản của từng khách hàng
# _account_name: Lưu tên chủ tài khoản
# __balance: Lưu số dư tài khoản

# validate_account_number() dùng @staticmethod vì chỉ kiểm tra dữ liệu đầu vào, không sử dụng self hoặc cls
# update_transaction_fee() dùng @classmethod vì thay đổi transaction_fee dùng chung cho toàn bộ lớp