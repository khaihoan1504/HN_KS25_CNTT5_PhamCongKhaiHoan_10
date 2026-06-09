companies = [
    {
        'id': "NCC001",
        'name': "Cong ty Nhua Binh Minh",
        'product': "Ong nhua PVC",
        'delivered': 5000,
        'error': 150,
        'percent': 3.0,
        'status': 'Đạt chuẩn'
    }
]

def check_valid_num(label):
    while True:
        try:
            value = int(input(f'{label}'))
            if value <= 0:
                print('Phải lớn hơn 0!')
                continue
            return value
        except ValueError:
            print('Phải là dữ liệu hợp lệ (số nguyên)!')


def get_num_inp(label):
    while True:
        value = input(f'{label}').strip()
        if not value:
            print('Không được để trống!')
            continue
        if not value.replace('.', '', 1).isdigit():
            print('Phải là số!')
            continue
        return value

def get_str_inp(label):
    while True:
        value = input(f'{label}').strip()
        if not value:
            print('Không được để trống!')
            continue
        return value

def check_exists_id(id, companies):
    for index, item in enumerate(companies):
        if id == item['id']:
            return index
    return False

def classify_status(percent):
    return 'Rủi ro (Xem xét chấm dứt)' if percent > 10 else('Cảnh báo (Cần cải tiến)' if percent > 5 else('Đạt chuẩn' if percent > 1 else 'Xuất sắc'))

def cal_percent(delivered, error):
    return (error / delivered) * 100

def display_companies(companies):
    if len(companies) == 0:
        print('Không có dữ liệu!')
    else:
        print(f'{"Mã NCC":<7} | {"Tên công ty":<30} | {"Mặt hàng chính":<15} | {"Tổng giao":<10} | {"Số lượng lỗi":<13} | {"Hạng uy tín"}')
        print('-'*110)
        for value in companies:
            print(f'{value['id']:<7} | {value['name']:<30} | {value['product']:<15} | {value['delivered']:<10} | {value['error']:<13} | {value['status']}')

def add_company(companies):
    while True:
        id = get_str_inp('Nhập ID nhà cung cấp mới: ').upper()
        if check_exists_id(id, companies) is not False:
            print('Mã ID đã tồn tại!')
            continue
        break
    name = get_str_inp('Nhập tên nhà cung cấp mới: ')
    product = get_str_inp('Nhập tên mặt hàng chính: ')
    delivered = check_valid_num('Nhập tổng số lượng giao ban đầu: ')
    error = check_valid_num('Nhập số lượng hàng lỗi ban đầu: ')
    percent = cal_percent(delivered, error)
    status = classify_status(percent)
    new_dict = {
        'id': id,
        'name': name,
        'product': product,
        'delivered': delivered,
        'error': error,
        'percent': percent,
        'status': status
    }
    companies.append(new_dict)
    print('Thêm mới thành công!')

def update_company(companies):
    id = get_str_inp('Nhập ID cần cập nhật: ').upper()
    index = check_exists_id(id, companies)
    if index is not False:
        product = get_str_inp('Nhập tên mặt hàng chính: ')
        delivered = check_valid_num('Nhập tổng số lượng giao ban đầu: ')
        error = check_valid_num('Nhập số lượng hàng lỗi ban đầu: ')
        percent = cal_percent(delivered, error)
        status = classify_status(percent)
        companies[index]['product'] = product
        companies[index]['delivered'] = delivered
        companies[index]['error'] = error
        companies[index]['percent'] = percent
        companies[index]['status'] = status
        print('Cập nhật thành công!')
    else:
        print('Không tìm thấy ID này!')

def delete_company(companies):
    id = get_str_inp('Nhập ID cần xóa: ').upper()
    index = check_exists_id(id, companies)
    if index is not False:
        companies.pop(index)
        print(f'Xóa thành công ID: {id}!')
    else:
        print('Không tìm thấy ID này!')

def search_company(companies):
    new_list = []
    while True:
        print('''1. Tìm chính xác theo Mã NCC
2. Tìm gần đúng theo Tên công ty/Nhà cung cấp
3. Thoát''')
        choice = get_str_inp('Nhập lựa chọn (1 - 3): ')
        print()
        match choice:
            case '1':
                id = get_str_inp('Nhập ID cần tìm: ').upper()
                index = check_exists_id(id, companies)
                if index is not False:
                    new_list.append(companies[index])
                    display_companies(new_list)
                else:
                    print('Không tìm thấy ID này!')
                print()
            case '2':
                key_word = get_str_inp('Nhập Tên công ty/Nhà công ty cần tìm: ')
                for value in companies:
                    if key_word.lower() in value['name'].lower():
                        new_list.append(value)
                display_companies(new_list)
                print()
            case '3':
                print('Thoát chức năng tìm kiếm!')
                break
            case _:
                print('Nhập sai lựa chọn!')

def filter_by_status(companies):
    if len(companies) == 0:
        print('Không có dữ liệu!')
    else:
        status_name = {
            'Xuất sắc': 0,
            'Đạt chuẩn': 0,
            'Cảnh báo (Cần cải tiến)': 0,
            'Rủi ro (Xem xét chấm dứt)': 0
        }
        for value in companies:
            if value['status'] == 'Xuất sắc':
                status_name['Xuất sắc'] += 1
            elif value['status'] == 'Đạt chuẩn':
                status_name['Đạt chuẩn'] += 1
            elif value['status'] == 'Cảnh báo (Cần cải tiến)':
                status_name['Cảnh báo (Cần cải tiến)'] += 1
            elif value['status'] == 'Rủi ro (Xem xét chấm dứt)':
                status_name['Rủi ro (Xem xét chấm dứt)'] += 1
        print(f'''Xuất sắc: {status_name['Xuất sắc']}
Đạt chuẩn: {status_name['Đạt chuẩn']}
Cảnh báo (Cần cải tiến): {status_name['Cảnh báo (Cần cải tiến)']}
Rủi ro (Xem xét chấm dứt): {status_name['Rủi ro (Xem xét chấm dứt)']}''')
        
while True:
    print('''=== Menu ===
1. Hiển thị danh sách đối tác
2. Thêm nhà cung ứng mới
3. Cập nhật dữ liệu kiểm hàng
4. Xóa nhà cung cấp
5. Tìm kiếm nhà cung cấp
6. Thống kê chất lượng nguồn cung
7. Thoát''')
    choice = get_num_inp('Nhập lựa chọn (1 - 7): ')
    print()
    match choice:
        case '1':
            display_companies(companies)
            print()
        case '2':
            add_company(companies)
            print()
        case '3':
            update_company(companies)
            print()
        case '4':
            delete_company(companies)
            print()
        case '5':
            search_company(companies)
            print()
        case '6':
            filter_by_status(companies)
            print()
        case '7':
            print('Thoát chương trình!')
            print()
        case _:
            print('Lựa chọn không hợp lệ!')

        
