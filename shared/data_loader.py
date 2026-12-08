import pandas as pd


def load_and_prepare_data(
    filepath='layer3_final/vietnam_provinces_2018_2023_merged.csv',
):
  df = pd.read_csv(filepath)

  # Tạo đặc trưng mới (Feature Engineering)
  df['TyLeDoThiHoa'] = (
      df['Dân số Thành thị (Nghìn người)'] / df['Tổng số dân (Nghìn người)']
  )
  df['TyLeHocSinhDanSo'] = df['Tổng số học sinh phổ thông (Người)'] / (
      df['Tổng số dân (Nghìn người)'] * 1000
  )

  X = df.drop(columns=['Vùng', 'Địa phương', 'Năm'])
  y = df['Vùng']
  groups = df['Địa phương']

  return X, y, groups