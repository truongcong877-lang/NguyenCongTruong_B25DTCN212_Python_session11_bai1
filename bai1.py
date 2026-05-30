product_info = ("SP001", "Áo polo nam", "Size L", 299000)

print(f'Mã sản phẩm: {product_info[0]}')
print(f'Tên sản phẩm: {product_info[1]}')
print(f'Số lượng thông tin sản phẩm: {len(product_info)}')

update_tuple = list(product_info)
update_tuple[3] = 279000
product_info = tuple(update_tuple)

print(f'Thông tin sản phẩm sau cập nhật: {product_info}')