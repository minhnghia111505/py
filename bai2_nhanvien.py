import pandas as pd

# 1. Tạo DataFrame ban đầu
def tao_dataframe():
    data = {
        "EmployeeID": [1, 2, 3, 4, 5],
        "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
        "Age": [25, 30, 35, 28, 39],
        "Department": ["HR", "IT", "IT", "IT", "HR"],
        "Salary": [50000, 60000, 70000, 80000, 90000]
    }
    df = pd.DataFrame(data)
    return df

# 2. Hiển thị dữ liệu
def hien_thi(df):
    print("DANH SÁCH NHÂN VIÊN")
    print(df)

# 3. Tìm và thêm nhân viên Frank nếu chưa có
def them_nhan_vien_frank(df):
    if not (df["Name"] == "Frank").any():
        df.loc[len(df)] = [6, "Frank", 28, "Marketing", 65000]
        print("\nĐã thêm nhân viên Frank")
    else:
        print("\nNhân viên Frank đã tồn tại")
    print(df)
    return df

# 4. Sửa thông tin nhân viên có EmployeeID = 3
def sua_nhan_vien(df):
    df.loc[df["EmployeeID"] == 3, ["Department", "Salary"]] = ["HR", 75000]
    print("\nSau khi sửa nhân viên ID = 3")
    print(df)
    return df

# 5. Xóa nhân viên có EmployeeID = 4
def xoa_nhan_vien(df):
    df = df[df["EmployeeID"] != 4]
    print("\nSau khi xóa nhân viên ID = 4")
    print(df)
    return df

# 6. Lọc dữ liệu theo yêu cầu
def loc_du_lieu(df):
    print("\nNhân viên phòng HR")
    print(df[df["Department"] == "HR"])

    print("\nNhân viên có lương > 60000")
    print(df[df["Salary"] > 60000])

    print("\nNhân viên trên 30 tuổi và làm ở IT")
    print(df[(df["Age"] >=30) & (df["Department"] == "IT")])

# 7. Tính tuổi trung bình nhân viên IT
def tuoi_trung_binh_it(df):
    tb = df.loc[df["Department"] == "IT", "Age"].mean()
    print(f"\nTuổi trung bình của nhân viên IT: {tb}")

# ================== MAIN ==================
def main():
    df = tao_dataframe()
    hien_thi(df)

    df = them_nhan_vien_frank(df)
    df = sua_nhan_vien(df)
    df = xoa_nhan_vien(df)

    loc_du_lieu(df)
    tuoi_trung_binh_it(df)

if __name__ == "__main__":
    main()
