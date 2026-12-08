<<<<<<< HEAD
import unicodedata
import pandas as pd
import re

# 1. Từ điển ánh xạ 63 tỉnh thành -> 6 vùng kinh tế
TINH_THANH_63 = {
    # Đồng bằng sông Hồng (11 tỉnh/thành)
    'Hà Nội': 'Đồng bằng sông Hồng',
    'Vĩnh Phúc': 'Đồng bằng sông Hồng',
    'Bắc Ninh': 'Đồng bằng sông Hồng',
    'Quảng Ninh': 'Đồng bằng sông Hồng',
    'Hải Dương': 'Đồng bằng sông Hồng',
    'Hải Phòng': 'Đồng bằng sông Hồng',
    'Hưng Yên': 'Đồng bằng sông Hồng',
    'Thái Bình': 'Đồng bằng sông Hồng',
    'Hà Nam': 'Đồng bằng sông Hồng',
    'Nam Định': 'Đồng bằng sông Hồng',
    'Ninh Bình': 'Đồng bằng sông Hồng',
    # Trung du và miền núi phía Bắc (14 tỉnh)
    'Hà Giang': 'Trung du và miền núi phía Bắc',
    'Cao Bằng': 'Trung du và miền núi phía Bắc',
    'Bắc Kạn': 'Trung du và miền núi phía Bắc',
    'Tuyên Quang': 'Trung du và miền núi phía Bắc',
    'Lào Cai': 'Trung du và miền núi phía Bắc',
    'Yên Bái': 'Trung du và miền núi phía Bắc',
    'Thái Nguyên': 'Trung du và miền núi phía Bắc',
    'Lạng Sơn': 'Trung du và miền núi phía Bắc',
    'Bắc Giang': 'Trung du và miền núi phía Bắc',
    'Phú Thọ': 'Trung du và miền núi phía Bắc',
    'Điện Biên': 'Trung du và miền núi phía Bắc',
    'Lai Châu': 'Trung du và miền núi phía Bắc',
    'Sơn La': 'Trung du và miền núi phía Bắc',
    'Hòa Bình': 'Trung du và miền núi phía Bắc',
    # Bắc Trung Bộ và Duyên hải miền Trung (14 tỉnh/thành)
    'Thanh Hóa': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Nghệ An': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Hà Tĩnh': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Quảng Bình': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Quảng Trị': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Thừa Thiên Huế': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Đà Nẵng': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Quảng Nam': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Quảng Ngãi': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Bình Định': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Phú Yên': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Khánh Hòa': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Ninh Thuận': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Bình Thuận': 'Bắc Trung Bộ và Duyên hải miền Trung',
    # Tây Nguyên (5 tỉnh)
    'Kon Tum': 'Tây Nguyên',
    'Gia Lai': 'Tây Nguyên',
    'Đắk Lắk': 'Tây Nguyên',
    'Đắk Nông': 'Tây Nguyên',
    'Lâm Đồng': 'Tây Nguyên',
    # Đông Nam Bộ (6 tỉnh/thành)
    'Bình Phước': 'Đông Nam Bộ',
    'Tây Ninh': 'Đông Nam Bộ',
    'Bình Dương': 'Đông Nam Bộ',
    'Đồng Nai': 'Đông Nam Bộ',
    'Bà Rịa - Vũng Tàu': 'Đông Nam Bộ',
    'TP. Hồ Chí Minh': 'Đông Nam Bộ',
    # Đồng bằng sông Cửu Long (13 tỉnh/thành)
    'Long An': 'Đồng bằng sông Cửu Long',
    'Tiền Giang': 'Đồng bằng sông Cửu Long',
    'Bến Tre': 'Đồng bằng sông Cửu Long',
    'Trà Vinh': 'Đồng bằng sông Cửu Long',
    'Vĩnh Long': 'Đồng bằng sông Cửu Long',
    'Đồng Tháp': 'Đồng bằng sông Cửu Long',
    'An Giang': 'Đồng bằng sông Cửu Long',
    'Kiên Giang': 'Đồng bằng sông Cửu Long',
    'Cần Thơ': 'Đồng bằng sông Cửu Long',
    'Hậu Giang': 'Đồng bằng sông Cửu Long',
    'Sóc Trăng': 'Đồng bằng sông Cửu Long',
    'Bạc Liêu': 'Đồng bằng sông Cửu Long',
    'Cà Mau': 'Đồng bằng sông Cửu Long',
}

CHUAN_HOA_TEN_TINH = {
    'TP.Hồ Chí Minh': 'TP. Hồ Chí Minh',
    'TP Hồ Chí Minh': 'TP. Hồ Chí Minh',
    'Thành phố Hồ Chí Minh': 'TP. Hồ Chí Minh',
    'Huế': 'Thừa Thiên Huế',
    'Thành phố Huế': 'Thừa Thiên Huế',
    'TP. Huế': 'Thừa Thiên Huế',
    'Thừa Thiên - Huế': 'Thừa Thiên Huế',
    'Thừa Thiên-Huế': 'Thừa Thiên Huế',
    'Bà Rịa-Vũng Tàu': 'Bà Rịa - Vũng Tàu',
    'Hoà Bình': 'Hòa Bình',
    'Thanh Hoá': 'Thanh Hóa',
    'Khánh Hoà': 'Khánh Hòa',
    'Đăk Lăk': 'Đắk Lắk',
    'Đăk Nông': 'Đắk Nông',
}
NAM_CHUAN = [2018, 2019, 2020, 2021, 2022, 2023]
def chuan_hoa_chuoi(text):
  if pd.isna(text):
    return text
  # Sửa lỗi ký tự Ð (U+00D0) thành Đ (U+0110) và chuẩn hóa Unicode NFC
  text = str(text).replace('\u00d0', '\u0110').replace('\u00f0', '\u0111')
  text = unicodedata.normalize('NFC', text)

  # Quy đổi các loại dấu gạch ngang dài về dấu gạch ngang thường '-'
  text = text.replace('–', '-').replace('—', '-')

  # Xóa bỏ chú thích (*) nếu có
  text = re.sub(r'\(\*\)', '', text)

  # QUAN TRỌNG: Nén mọi cụm 2, 3 dấu cách (hoặc khoảng trắng ẩn) thành 1 dấu cách chuẩn
  text = re.sub(r'\s+', ' ', text).strip()

=======
import unicodedata
import pandas as pd
import re

# 1. Từ điển ánh xạ 63 tỉnh thành -> 6 vùng kinh tế
TINH_THANH_63 = {
    # Đồng bằng sông Hồng (11 tỉnh/thành)
    'Hà Nội': 'Đồng bằng sông Hồng',
    'Vĩnh Phúc': 'Đồng bằng sông Hồng',
    'Bắc Ninh': 'Đồng bằng sông Hồng',
    'Quảng Ninh': 'Đồng bằng sông Hồng',
    'Hải Dương': 'Đồng bằng sông Hồng',
    'Hải Phòng': 'Đồng bằng sông Hồng',
    'Hưng Yên': 'Đồng bằng sông Hồng',
    'Thái Bình': 'Đồng bằng sông Hồng',
    'Hà Nam': 'Đồng bằng sông Hồng',
    'Nam Định': 'Đồng bằng sông Hồng',
    'Ninh Bình': 'Đồng bằng sông Hồng',
    # Trung du và miền núi phía Bắc (14 tỉnh)
    'Hà Giang': 'Trung du và miền núi phía Bắc',
    'Cao Bằng': 'Trung du và miền núi phía Bắc',
    'Bắc Kạn': 'Trung du và miền núi phía Bắc',
    'Tuyên Quang': 'Trung du và miền núi phía Bắc',
    'Lào Cai': 'Trung du và miền núi phía Bắc',
    'Yên Bái': 'Trung du và miền núi phía Bắc',
    'Thái Nguyên': 'Trung du và miền núi phía Bắc',
    'Lạng Sơn': 'Trung du và miền núi phía Bắc',
    'Bắc Giang': 'Trung du và miền núi phía Bắc',
    'Phú Thọ': 'Trung du và miền núi phía Bắc',
    'Điện Biên': 'Trung du và miền núi phía Bắc',
    'Lai Châu': 'Trung du và miền núi phía Bắc',
    'Sơn La': 'Trung du và miền núi phía Bắc',
    'Hòa Bình': 'Trung du và miền núi phía Bắc',
    # Bắc Trung Bộ và Duyên hải miền Trung (14 tỉnh/thành)
    'Thanh Hóa': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Nghệ An': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Hà Tĩnh': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Quảng Bình': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Quảng Trị': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Thừa Thiên Huế': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Đà Nẵng': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Quảng Nam': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Quảng Ngãi': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Bình Định': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Phú Yên': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Khánh Hòa': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Ninh Thuận': 'Bắc Trung Bộ và Duyên hải miền Trung',
    'Bình Thuận': 'Bắc Trung Bộ và Duyên hải miền Trung',
    # Tây Nguyên (5 tỉnh)
    'Kon Tum': 'Tây Nguyên',
    'Gia Lai': 'Tây Nguyên',
    'Đắk Lắk': 'Tây Nguyên',
    'Đắk Nông': 'Tây Nguyên',
    'Lâm Đồng': 'Tây Nguyên',
    # Đông Nam Bộ (6 tỉnh/thành)
    'Bình Phước': 'Đông Nam Bộ',
    'Tây Ninh': 'Đông Nam Bộ',
    'Bình Dương': 'Đông Nam Bộ',
    'Đồng Nai': 'Đông Nam Bộ',
    'Bà Rịa - Vũng Tàu': 'Đông Nam Bộ',
    'TP. Hồ Chí Minh': 'Đông Nam Bộ',
    # Đồng bằng sông Cửu Long (13 tỉnh/thành)
    'Long An': 'Đồng bằng sông Cửu Long',
    'Tiền Giang': 'Đồng bằng sông Cửu Long',
    'Bến Tre': 'Đồng bằng sông Cửu Long',
    'Trà Vinh': 'Đồng bằng sông Cửu Long',
    'Vĩnh Long': 'Đồng bằng sông Cửu Long',
    'Đồng Tháp': 'Đồng bằng sông Cửu Long',
    'An Giang': 'Đồng bằng sông Cửu Long',
    'Kiên Giang': 'Đồng bằng sông Cửu Long',
    'Cần Thơ': 'Đồng bằng sông Cửu Long',
    'Hậu Giang': 'Đồng bằng sông Cửu Long',
    'Sóc Trăng': 'Đồng bằng sông Cửu Long',
    'Bạc Liêu': 'Đồng bằng sông Cửu Long',
    'Cà Mau': 'Đồng bằng sông Cửu Long',
}

CHUAN_HOA_TEN_TINH = {
    'TP.Hồ Chí Minh': 'TP. Hồ Chí Minh',
    'TP Hồ Chí Minh': 'TP. Hồ Chí Minh',
    'Thành phố Hồ Chí Minh': 'TP. Hồ Chí Minh',
    'Huế': 'Thừa Thiên Huế',
    'Thành phố Huế': 'Thừa Thiên Huế',
    'TP. Huế': 'Thừa Thiên Huế',
    'Thừa Thiên - Huế': 'Thừa Thiên Huế',
    'Thừa Thiên-Huế': 'Thừa Thiên Huế',
    'Bà Rịa-Vũng Tàu': 'Bà Rịa - Vũng Tàu',
    'Hoà Bình': 'Hòa Bình',
    'Thanh Hoá': 'Thanh Hóa',
    'Khánh Hoà': 'Khánh Hòa',
    'Đăk Lăk': 'Đắk Lắk',
    'Đăk Nông': 'Đắk Nông',
}
NAM_CHUAN = [2018, 2019, 2020, 2021, 2022, 2023]
def chuan_hoa_chuoi(text):
  if pd.isna(text):
    return text
  # Sửa lỗi ký tự Ð (U+00D0) thành Đ (U+0110) và chuẩn hóa Unicode NFC
  text = str(text).replace('\u00d0', '\u0110').replace('\u00f0', '\u0111')
  text = unicodedata.normalize('NFC', text)

  # Quy đổi các loại dấu gạch ngang dài về dấu gạch ngang thường '-'
  text = text.replace('–', '-').replace('—', '-')

  # Xóa bỏ chú thích (*) nếu có
  text = re.sub(r'\(\*\)', '', text)

  # QUAN TRỌNG: Nén mọi cụm 2, 3 dấu cách (hoặc khoảng trắng ẩn) thành 1 dấu cách chuẩn
  text = re.sub(r'\s+', ' ', text).strip()

>>>>>>> b5b4d59 (chore: update and remove comments)
  return CHUAN_HOA_TEN_TINH.get(text, text)