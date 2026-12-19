
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Ho_ten": ["An", "Binh", "Chi", "Dung", "Ha",
               "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen_can": [8, 9, 7, 10, 8, 7, 9, 8, 7, 10],
    "Giua_ky": [7, 8, 6, 9, 7, 6, 8, 7, 8, 9],
    "Cuoi_ky": [8, 9, 7, 9, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.dataframe(df, use_container_width=True)
st.metric("Điểm trung bình", round(df["Tong_ket"].mean(), 2))
st.metric("Số sinh viên đạt", int((df["Tong_ket"] >= 5).sum()))

st.subheader("Xem chi tiết sinh viên")
ten = st.selectbox("Chọn sinh viên", df["Ho_ten"])
st.write(df[df["Ho_ten"] == ten])

st.subheader("Biểu đồ điểm tổng kết")
st.bar_chart(df.set_index("Ho_ten")["Tong_ket"])

st.caption("Người thực hiện: Thu Thảo | MSSV: 051308004741 | STT: 42")
