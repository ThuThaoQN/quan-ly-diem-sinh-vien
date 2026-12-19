import altair as alt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Ho_ten": ["An", "Binh", "Chi", "Dung", "Ha",
               "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen_can": [8, 9, 7, 10, 8, 7, 9, 8, 7, 10],
    "Giua_ky": [7, 8, 6, 9, 7, 6, 8, 7, 8, 9],
    "Cuoi_ky": [8, 9, 7, 9, 8, 7, 9, 8, 8, 10],
}

df = pd.DataFrame(data)
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
).round(2)


def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    return "Yếu"


df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Bảng điểm của 10 sinh viên
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# Thống kê lớp học (ý 3, 4, 5)
col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{df['Tong_ket'].mean():.2f}")
with col2:
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{int((df['Tong_ket'] >= 5).sum())} / {len(df)}")

diem_cao_nhat = df["Tong_ket"].max()
diem_thap_nhat = df["Tong_ket"].min()
sv_cao_nhat = ", ".join(df.loc[df["Tong_ket"] == diem_cao_nhat, "Ho_ten"])
sv_thap_nhat = ", ".join(df.loc[df["Tong_ket"] == diem_thap_nhat, "Ho_ten"])

col3, col4 = st.columns(2)
with col3:
    st.success(f"**Sinh viên điểm tổng kết cao nhất:** {sv_cao_nhat} ({diem_cao_nhat:.2f} điểm)")
with col4:
    st.warning(f"**Sinh viên điểm tổng kết thấp nhất:** {sv_thap_nhat} ({diem_thap_nhat:.2f} điểm)")

# Chọn sinh viên và hiển thị chi tiết (ý 6, 7)
st.subheader("Xem chi tiết sinh viên")
ten = st.selectbox("Chọn sinh viên", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
c2.metric("Giữa kỳ", f"{sv['Giua_ky']:.1f}")
c3.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.1f}")
c4.metric("Điểm tổng kết", f"{sv['Tong_ket']:.2f}")
c5.metric("Xếp loại", sv["Xep_loai"])

# Biểu đồ cột điểm tổng kết (ý 8 - cố định trục Y từ 0 đến 10)
st.subheader("Biểu đồ điểm tổng kết")
bars = (
    alt.Chart(df)
    .mark_bar()
    .encode(
        x=alt.X("Ho_ten:N", title="Họ tên", sort=None, axis=alt.Axis(labelAngle=0)),
        y=alt.Y("Tong_ket:Q", title="Điểm tổng kết", scale=alt.Scale(domain=[0, 10])),
        tooltip=["Ho_ten", alt.Tooltip("Tong_ket:Q", format=".2f")],
    )
)
labels = (
    alt.Chart(df)
    .mark_text(dy=-8, fontSize=12)
    .encode(
        x=alt.X("Ho_ten:N", sort=None),
        y=alt.Y("Tong_ket:Q", scale=alt.Scale(domain=[0, 10])),
        text=alt.Text("Tong_ket:Q", format=".2f"),
    )
)
st.altair_chart((bars + labels).properties(height=400), use_container_width=True)

# Thông tin người thực hiện (ý 9)
st.caption("Người thực hiện: Thu Thảo | MSSV: 051308004741 | STT: 42")
