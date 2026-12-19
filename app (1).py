import altair as alt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quản Lý Điểm Sinh Viên", page_icon="🎓", layout="wide")

# --- CẤU HÌNH THÔNG TIN NGƯỜI TẠO (thay bằng thông tin của bạn) ---
CREATOR_NAME = "Nguyễn Văn A"
CREATOR_MSSV = "20123456"

# --- DỮ LIỆU MẪU 10 SINH VIÊN (thay bằng dữ liệu từ chương trình trước nếu có) ---
data = [
    {"Họ tên": "Nguyễn Minh Anh", "Chuyên cần": 9.5, "Giữa kỳ": 8.5, "Cuối kỳ": 9.0},
    {"Họ tên": "Trần Quốc Bảo", "Chuyên cần": 8.0, "Giữa kỳ": 7.0, "Cuối kỳ": 7.5},
    {"Họ tên": "Lê Hoàng Châu", "Chuyên cần": 10.0, "Giữa kỳ": 9.0, "Cuối kỳ": 9.5},
    {"Họ tên": "Phạm Gia Dũng", "Chuyên cần": 7.0, "Giữa kỳ": 5.5, "Cuối kỳ": 6.0},
    {"Họ tên": "Huỳnh Thị Em", "Chuyên cần": 6.5, "Giữa kỳ": 4.0, "Cuối kỳ": 4.5},
    {"Họ tên": "Võ Thành Phát", "Chuyên cần": 9.0, "Giữa kỳ": 8.0, "Cuối kỳ": 8.0},
    {"Họ tên": "Đặng Ngọc Giàu", "Chuyên cần": 8.5, "Giữa kỳ": 6.5, "Cuối kỳ": 7.0},
    {"Họ tên": "Bùi Đức Huy", "Chuyên cần": 5.0, "Giữa kỳ": 3.5, "Cuối kỳ": 4.0},
    {"Họ tên": "Đỗ Khánh Linh", "Chuyên cần": 9.0, "Giữa kỳ": 7.5, "Cuối kỳ": 8.5},
    {"Họ tên": "Ngô Tuấn Kiệt", "Chuyên cần": 7.5, "Giữa kỳ": 5.0, "Cuối kỳ": 5.0},
]


def xep_loai(diem_tk: float) -> str:
    if diem_tk >= 8.5:
        return "Giỏi"
    if diem_tk >= 7.0:
        return "Khá"
    if diem_tk >= 5.0:
        return "Trung bình"
    return "Yếu"


# Tạo bảng điểm và tính Điểm tổng kết (10% Chuyên cần + 30% Giữa kỳ + 60% Cuối kỳ)
df = pd.DataFrame(data)
df["Tổng kết"] = (
    df["Chuyên cần"] * 0.1 + df["Giữa kỳ"] * 0.3 + df["Cuối kỳ"] * 0.6
).round(2)
df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 1. Tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Bảng điểm của 10 sinh viên
st.subheader("Bảng điểm sinh viên")
st.dataframe(
    df[["Họ tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ", "Tổng kết", "Xếp loại"]],
    use_container_width=True,
    hide_index=True,
)

# 3, 4, 5. Thống kê lớp học
diem_tb = df["Tổng kết"].mean()
diem_cao_nhat = df["Tổng kết"].max()
diem_thap_nhat = df["Tổng kết"].min()
ds_cao_nhat = ", ".join(df.loc[df["Tổng kết"] == diem_cao_nhat, "Họ tên"].tolist())
ds_thap_nhat = ", ".join(df.loc[df["Tổng kết"] == diem_thap_nhat, "Họ tên"].tolist())
so_sv_dat = int((df["Tổng kết"] >= 5.0).sum())

st.subheader("Thống kê lớp học")
col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
with col2:
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat} / {len(df)}")

col3, col4 = st.columns(2)
with col3:
    st.success(
        f"**Sinh viên điểm tổng kết cao nhất:** {ds_cao_nhat} ({diem_cao_nhat:.2f} điểm)"
    )
with col4:
    st.warning(
        f"**Sinh viên điểm tổng kết thấp nhất:** {ds_thap_nhat} ({diem_thap_nhat:.2f} điểm)"
    )

st.divider()

# 6 & 7. Selectbox chọn sinh viên và hiển thị điểm chi tiết
st.subheader("Tra cứu điểm theo sinh viên")
ten_sv = st.selectbox("Chọn sinh viên:", df["Họ tên"].tolist())
thong_tin = df[df["Họ tên"] == ten_sv].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", f"{thong_tin['Chuyên cần']:.2f}")
c2.metric("Giữa kỳ", f"{thong_tin['Giữa kỳ']:.2f}")
c3.metric("Cuối kỳ", f"{thong_tin['Cuối kỳ']:.2f}")
c4.metric("Điểm tổng kết", f"{thong_tin['Tổng kết']:.2f}")
c5.metric("Xếp loại", thong_tin["Xếp loại"])

st.divider()

# 8. Biểu đồ cột điểm tổng kết của 10 sinh viên (cố định trục Y từ 0 đến 10)
st.subheader("Biểu đồ cột điểm tổng kết của 10 sinh viên")
chart_df = df[["Họ tên", "Tổng kết"]].copy()
chart_df["Tổng kết"] = pd.to_numeric(chart_df["Tổng kết"], errors="coerce")

bars = (
    alt.Chart(chart_df)
    .mark_bar()
    .encode(
        x=alt.X("Họ tên:N", title="Họ tên", sort=None, axis=alt.Axis(labelAngle=-30)),
        y=alt.Y(
            "Tổng kết:Q",
            title="Điểm tổng kết",
            scale=alt.Scale(domain=[0, 10]),
        ),
        tooltip=["Họ tên", alt.Tooltip("Tổng kết:Q", format=".2f")],
    )
)

labels = (
    alt.Chart(chart_df)
    .mark_text(dy=-8, fontSize=12)
    .encode(
        x=alt.X("Họ tên:N", sort=None),
        y=alt.Y("Tổng kết:Q", scale=alt.Scale(domain=[0, 10])),
        text=alt.Text("Tổng kết:Q", format=".2f"),
    )
)

st.altair_chart((bars + labels).properties(height=400), use_container_width=True)

# 9. Họ tên và MSSV người tạo ở cuối trang (cỡ chữ nhỏ)
st.divider()
st.caption(f"Người thực hiện: {CREATOR_NAME} — MSSV: {CREATOR_MSSV}")
