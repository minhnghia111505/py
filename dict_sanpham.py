def nhap_sp():
    sp = {}
    n = int(input("Nhập số sp :"))
    for i in range(n):
        print(f"Nhập sp thứ {i+1}:")
        ma = input(" Mã sp:")
        sl = int(input(" Số lượng:"))
        sp[ma]=sl
    return sp

def nhap_loai_sp():
    loai = {}
    m = int(input("Nhập số loại sp:"))
    for i in range(m):
        print(f"Nhập loại sp thứ {i+1}:")
        ma_loai = input(" Mã loại:")
        ten_loai = input(" Tên loại: ")
        loai[ma_loai] = ten_loai
    return loai

def hien_thi(td, tieu_de, cot1, cot2):
    print(f"{tieu_de}")
    print(f"{cot1:<10} {cot2}")
    print("-"*20)

    for k, v in td.items():
        print(f"{k:<10} {v}")

def cap_nhat_sp01(sp):
    if "sp01" in sp:
        sp["sp01"] =100
        print("Đã cập nhật sl")
    else :
        sp["sp01"] = 100
        print("Đã thêm sp01")
#cách nhập khi ko có
def check(sp) : 
    if "SP01" in sp : 
        sp["SP01"] = 100 
        print("Đã cập nhật sl SP01")
    else : 
        print ("Chưa có ! Nhập thông tin : ")
        sl = int ( input (" Số lượng : "))
        sp["SP01"] = sl 

def xoa(sp):
    ds_xoa = []
    for ma, sl in sp.items():
        if sl == 0:
            ds_xoa.append(ma)
    for ma in ds_xoa:
        del sp[ma]

def chuyen_sang_list(sp):
    ds_ma = list(sp.keys())
    ds_sl = list(sp.values())
    return ds_ma,ds_sl

def main():
    san_pham = nhap_sp()
    loai_sp = nhap_loai_sp()

    hien_thi(san_pham, "Từ điển sản phẩm", "Mã sp", "Số lượng")
    hien_thi(loai_sp,"Từ điển loại sp", "mã loại", "tên loại")
    
    cap_nhat_sp01(san_pham)
    check(san_pham)
    xoa(san_pham)
    ds_ma, ds_sl = chuyen_sang_list(san_pham)
    print("Danh sách 3mã sp đầu:", ds_ma[:3])
    print("Danh sách 3 số lượng cuối:", ds_sl[-3:])

if __name__ == "__main__":
    main()