
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

data = {
    "Họ và tên": [
        "Huỳnh Lê Ngọc Mỹ",
        "Ngô Thị Như Ý",
        "Hoàng Trọng Ân",
        "Nguyễn Trường Hải",
        "Châu Nhật Đăng",
        "Đặng Ngọc Quỳnh Như",
        "Phan Hoàng Nguyên",
        "Nguyễn Minh Trí",
        "Nguyễn Thanh Hậu",
        "Đặng Kiến Hân"
    ],

    "Chuyên cần": [9, 9, 7, 7, 9, 6, 6, 7, 9, 10],

    "Giữa kỳ": [7, 5.5, 8, 9, 7, 6, 9, 7, 8, 8],

    "Cuối kỳ": [8, 9, 7.5, 8, 10, 6, 9, 8, 9, 9.5]
}

df = pd.DataFrame(data)

df["Tổng kết"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")

st.write(
    "Ứng dụng quản lý và thống kê kết quả học tập của sinh viên."
)

st.subheader("1. Bảng điểm sinh viên")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

st.subheader("2. Thống kê kết quả học tập")

diem_tb = df["Tổng kết"].mean()

sv_cao_nhat = df.loc[df["Tổng kết"].idxmax()]

sv_thap_nhat = df.loc[df["Tổng kết"].idxmin()]

so_sv_dat = (df["Tổng kết"] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", round(diem_tb, 2))

col2.metric("Điểm cao nhất", round(sv_cao_nhat["Tổng kết"], 2))

col3.metric("Điểm thấp nhất", round(sv_thap_nhat["Tổng kết"], 2))

col4.metric("Số sinh viên đạt", int(so_sv_dat))

st.write(
    "Sinh viên có điểm cao nhất:",
    sv_cao_nhat["Họ và tên"]
)

st.write(
    "Sinh viên có điểm thấp nhất:",
    sv_thap_nhat["Họ và tên"]
)

st.subheader("3. Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Họ và tên"]
)

sv = df[df["Họ và tên"] == ten_sv].iloc[0]

st.write("### Kết quả học tập:", ten_sv)

col1, col2, col3 = st.columns(3)

col1.metric("Chuyên cần", sv["Chuyên cần"])

col2.metric("Giữa kỳ", sv["Giữa kỳ"])

col3.metric("Cuối kỳ", sv["Cuối kỳ"])

col1, col2 = st.columns(2)

col1.metric("Điểm tổng kết", round(sv["Tổng kết"], 2))

col2.metric("Xếp loại", sv["Xếp loại"])

st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(12, 6))

ax.bar(df["Họ và tên"], df["Tổng kết"])

ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")

ax.set_xlabel("Họ và tên sinh viên")

ax.set_ylabel("Điểm tổng kết")

ax.set_ylim(0, 10)

plt.xticks(rotation=45, ha="right")

ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

st.pyplot(fig)

st.divider()

st.caption("Người tạo ứng dụng: Nguyễn Thị Minh Anh")

st.caption("MSSV: 082308013481")
