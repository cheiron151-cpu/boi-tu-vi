import streamlit as st
import random

van_menh = {
    1: "Hôm nay bạn tỏa sáng như mặt trời ☀️ Mọi việc đều thuận lợi.",
    2: "Vận may đang trên đường đến, hãy chờ thêm 5 phút ⏳",
    3: "Một tin vui sắp đến — có thể là tiền, có thể là... cũng tiền 💰",
    4: "Hôm nay hợp làm việc một mình, tránh họp hành vô bổ 📵",
    5: "Năng lượng dồi dào! Nhưng đừng uống thêm cà phê ☕⚠️",
    6: "Ai đó đang nghĩ đến bạn. Có thể là sếp. Không nhất thiết là tin tốt 👀",
    7: "Ngày của sự sáng tạo — mọi ý tưởng điên rồ đều có giá trị 💡",
    8: "Tài lộc hanh thông, nhưng tránh mua đồ online lúc buồn 🛒",
    9: "Hôm nay là ngày tốt để bắt đầu thứ gì đó mới 🚀",
}

loi_ket = [
    "Độ chính xác: 99% (1% còn lại do bạn chưa đủ tin tưởng) 🔮",
    "Tin hoặc không tin là quyền của bạn 😄",
    "Kết quả này được tính bằng thuật toán bí mật gia truyền 🧙",
    "Chia sẻ cho bạn bè để họ cũng biết vận mệnh hôm nay 📲",
    "Nếu không đúng, hãy thử lại vào ngày mai 🌅",
]

st.title("🔮 Bói Tử Vi")

ten = st.text_input("Tên của bạn:")
ngay_sinh = st.text_input("Ngày sinh (dd/mm/yyyy):")

if st.button("Xem vận mệnh!"):
    if ten and ngay_sinh:
        cac_chu_so = [int(c) for c in ngay_sinh if c.isdigit()]
        tong = sum(cac_chu_so)
        while tong >= 10:
            tong = sum([int(c) for c in str(tong)])
        con_so_may_man = tong

        st.subheader(f"Vận mệnh của {ten} 🌟")
        st.metric("Con số may mắn", con_so_may_man)
        st.info(van_menh[con_so_may_man])
        st.caption(random.choice(loi_ket))
    else:
        st.warning("Bạn chưa nhập đủ thông tin!")
