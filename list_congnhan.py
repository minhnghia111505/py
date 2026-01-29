def nhap():
    ds= []
    n = int(input("nhập số công nhân"))
    for i in range(n):
        print(f"Nhập cn thu {i+1}")
        cn = {}
        cn["ma"] = input("mã:")
        cn["ho_ten"]= input("họ tên: ")
        cn["luong_ngay"] = float(input("lương ngày: "))
        cn["so_ngay_cong"] = int(input("so ngay cong"))
        cn["phu_cap"] = float(input("phụ cấp: "))
        ds.append(cn)
    return ds

def tinh_luong_cb(cn):
    return cn["luong_ngay"] * cn["so_ngay_cong"]

def tinh_tong_thu_nhap(cn):
    return tinh_luong_cb(cn) + cn["phu_cap"]

def hien_thi(ds):
    print("Danh sách công nhân")
    print("-"*80)
    print(f"{'Mã':<5} {'Họ tên':<18} {'Lương/ngày':^10} {'Ngày công':^10} {'Phụ cấp':^10} {'Tổng thu nhập':^12}")
    print("-"* 80)
    for cn in ds:
        tong = tinh_tong_thu_nhap(cn)
        print(f"{cn['ma']:<5} {cn['ho_ten']:<18} "
              f"{cn['luong_ngay']:^10,.0f} {cn['so_ngay_cong']:^10} "
              f"{cn['phu_cap']:^10,.0f} {tong:^12,.0f}")
    print("-"*80)

def tim_thu_nhap_max(ds):
    max_thu = tinh_tong_thu_nhap(ds[0])
    for cn in ds:
        tong = tinh_tong_thu_nhap(cn)
        if tong > max_thu:
            max_thu = tong
    print("công nhân có tổng thu nhập lớn nhất :")
    for cn in ds:
        if tinh_tong_thu_nhap(cn)  == max_thu:
            print("-", cn["ho_ten"], ":", f"{max_thu:,.0f}")
    
def dem_cn(ds):
        dem = 0
        for cn in ds:
            if (cn["luong_ngay"] !=0 and 
                cn["phu_cap"] != 0 and
                tinh_tong_thu_nhap(cn) > 1000000 ):
                dem +=1
        return dem
def main():
        ds = nhap()
        hien_thi(ds)
        tim_thu_nhap_max(ds)
        so_cn = dem_cn(ds)
        print("số công nhân có tổng thu nhập lớn hơn 1.000.000 là:", so_cn)

if __name__ == "__main__":
     main()