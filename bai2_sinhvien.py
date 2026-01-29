import pandas as pd

def tao_dataframe():

    data = {
            "MaSV":  ["SV01", "SV02", "SV03", "SV04", "SV05"],
            "HoTen": ["An",   "Bình", "Chi",  "Dũng", "Hà"],
            "Tuoi":  [19,     20,    21,     19,     22],
            "DiemTB":[7.5, 8.2,    6.0,    9.0,    6.8]
        }
    df = pd.DataFrame(data)
    return df
def hien_thi(df):
    print("DANH SÁCH SINH VIEN")
    print(df)

    print("chỉ cột họ tên và điểm tb")
    print(df[["HoTen","DiemTB"]])

    print("thông tin sv ở dòng thứ 2")
    print(df.iloc[1])

def them_cot_xep_loai(df):
    def xep_loai(diem):
        if diem >=8.0:
            return "giỏi"
        elif diem >= 6.5:
            return "khá"
        else:
            return "trung bình"
    df["XepLoai"] = df["DiemTB"].apply(xep_loai)
    print("sau khi thêm cột xếp loại")
    print(df)
    return df

def loc_sv(df):
    dk = (df["DiemTB"] >= 7.0 ) & (df["Tuoi"] >= 20)
    df_loc = df.loc[dk]
    print("sinh vien có diểm tb trên 7 và tuổi lớn hơn 20 là:")
    print(df_loc)
    return df_loc

def xoa_dl(df):
    df_xoa = df[df["MaSV"] != "SV02"]
    print("sau khi xóa sv 02")
    print(df_xoa)
    df_xoa_cot = df_xoa.drop(columns= ["Tuoi"])

    print("sau khi xoa cột tuổi")
    print(df_xoa_cot)

    return df_xoa

def ghi_file(df, ten_file):
    df.to_csv(ten_file, index = False)
    print(f"đã ghi dữ liệu ra file")

def doc_file_csv(ten_file):
    df = pd.read_csv(ten_file)
    print(f"\nĐã đọc dữ liệu từ file {ten_file}")
    return df

def sap_xep_theo_tuoi(df):
    df_sx = df.sort_values(by="Tuoi", ascending=True)
    print("DANH SÁCH SINH VIÊN SẮP XẾP THEO TUỔI (TĂNG DẦN)")
    print(df_sx)
    return df_sx

def sap_xep_theo_diem(df):
    df_sx = df.sort_values(by="DiemTB", ascending=False)
    print("DANH SÁCH SINH VIÊN SẮP XẾP THEO ĐIỂM TB (GIẢM DẦN)")
    print(df_sx)
    return df_sx

def them_sinh_vien_loc(df, ma, ten, tuoi, diem):
    df.loc[len(df)] = [ma, ten, tuoi, diem]
    print("Sau khi thêm sv mới")
    print(df)
    return df

def main():
    df = tao_dataframe()
    hien_thi(df)
    df = them_sinh_vien_loc(df, "SV06", "Lan", 21, 8.6)

    df = them_cot_xep_loai(df)
    df_loc = loc_sv(df)
    df_sau_xoa = xoa_dl(df)
    ghi_file(df_sau_xoa,"sv.csv")

    df_doc = doc_file_csv("sv.csv")
    print("\nDỮ LIỆU ĐỌC TỪ FILE CSV:")
    print(df_doc)

    df_sx_tuoi = sap_xep_theo_tuoi(df)
    df_sx_diem = sap_xep_theo_diem(df)

if __name__ == "__main__":
    main()
