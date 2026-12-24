import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu 10 sinh viên
data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8.0, 8.5, 7.0, 9.5, 7.5, 6.5, 9.0, 7.0, 8.0, 9.5],
    "Giua_ky":    [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Cuoi_ky":    [7.8, 8.4, 6.3, 9.2, 7.2, 5.8, 8.7, 7.0, 7.4, 9.4],
}
df = pd.DataFrame(data)

df["Tong_ket"] = (
    0.20 * df["Chuyen_can"]
    + 0.30 * df["Giua_ky"]
    + 0.50 * df["Cuoi_ky"]
).round(2)

def xep_loai(diem: float) -> str:
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("Bảng điểm sinh viên")
df_display = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại",
})
st.dataframe(df_display, use_container_width=True, hide_index=True)

# Thống kê tổng quan
diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5.0).sum())

st.subheader("Thống kê lớp")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_max['Ho_ten']} ({sv_max['Tong_ket']:.2f})")
c3.metric("Thấp nhất", f"{sv_min['Ho_ten']} ({sv_min['Tong_ket']:.2f})")
c4.metric("Số SV đạt (≥ 5.0)", f"{so_dat}/{len(df)}")

# Danh sách xổ xuống chọn sinh viên
st.subheader("Tra cứu chi tiết sinh viên")
ten_chon = st.selectbox("Chọn sinh viên", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == ten_chon].iloc[0]

s1, s2, s3, s4, s5 = st.columns(5)
s1.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
s2.metric("Giữa kỳ", f"{sv['Giua_ky']:.1f}")
s3.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.1f}")
s4.metric("Điểm tổng kết", f"{sv['Tong_ket']:.2f}")
s5.metric("Xếp loại", sv["Xep_loai"])

# Biểu đồ cột
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(9, 4.5))
bars = ax.bar(df["Ho_ten"], df["Tong_ket"], color="#5B9BF9")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ và tên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.5)

for bar in bars:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width() / 2, h + 0.15, f"{h:.2f}", ha="center", fontsize=9)

st.pyplot(fig)

# Footer chữ nhỏ
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center; margin-top: 32px;'>"
    "Người tạo ứng dụng: Đào Thị Thanh Thảo — MSSV: 045308000161"
    "</p>",
    unsafe_allow_html=True,
)
