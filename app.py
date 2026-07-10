import streamlit as st
import time

# ==========================================
# 1. ตั้งค่าหน้าตาของเว็บ
# ==========================================
st.set_page_config(page_title="Athena Cafe", page_icon="☕")

# ==========================================
# แสดงรูปป้ายร้าน
# เปลี่ยนชื่อไฟล์เป็น banner.png หรือ athena.png ตามไฟล์ที่มี
# ==========================================
try:
    st.image("shop.png", use_container_width=True)
except:
    st.warning("⚠️ ยังไม่ได้ใส่รูปป้ายร้าน หรือพิมพ์ชื่อรูปผิดครับ")

st.title("☕ Athena Cafe")
st.caption("เจ้าของร้าน : คิมมินแจ้")

# ==========================================
# 2. คำถาม - คำตอบ
# ==========================================
FAQ_RESPONSES = {
    "เปิด": "☕ Athena Cafe เปิดให้บริการทุกวัน เวลา 08.00 น. - 20.00 น. ยินดีต้อนรับลูกค้าทุกท่านครับ",

    "โปรโมชัน": "🎉 โปรโมชันประจำเดือน ซื้อกาแฟ 2 แก้ว รับฟรีครัวซองต์ 1 ชิ้น และสะสมครบ 10 แก้ว รับฟรี 1 แก้วครับ",

    "อยู่ที่ไหน": "📍 Athena Cafe ตั้งอยู่หน้าวิทยาลัยเทคนิคเดชอุดม ติดถนนใหญ่ มีที่จอดรถสะดวก สามารถค้นหา 'Athena Cafe' บน Google Maps ได้เลยครับ",

    "เดลิเวอรี": "🛵 ได้ครับ สามารถสั่งผ่าน GrabFood, LINE MAN และ Foodpanda หรือโทรสั่งกับทางร้านโดยตรงได้ครับ",

    "ครูแจ้": "😎 สวัสดีครับ ผมแจ้ คนหล่อหน้าตาดี ตัวตึงสายคอนเท้น"
}

# ==========================================
# 3. ประวัติแชต
# ==========================================
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": """สวัสดีครับ 😊 ยินดีต้อนรับสู่ Athena Cafe ☕

สอบถามได้ เช่น
• ร้านเปิดกี่โมงครับ
• มีโปรโมชันอะไรบ้าง
• ร้านอยู่ที่ไหน
• สั่งเดลิเวอรีได้ไหม
"""
        }
    ]

# แสดงข้อความเก่า
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==========================================
# 4. เอฟเฟกต์พิมพ์ทีละตัว
# ==========================================
def simulate_streaming(text):
    for char in text:
        yield char
        time.sleep(0.02)

# ==========================================
# 5. รับข้อความจากผู้ใช้
# ==========================================
if prompt := st.chat_input("พิมพ์คำถามที่นี่..."):

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # ==========================================
    # คำตอบเริ่มต้น
    # ==========================================
    bot_reply = "❌ ไม่เข้าใจในคำถามนะครับ โปรดถามใหม่อีกครั้งครับ 😊"

    # ค้นหาคำสำคัญ
    for keyword, response in FAQ_RESPONSES.items():
        if keyword in prompt:
            bot_reply = response
            break

    # ==========================================
    # แสดงคำตอบ
    # ==========================================
    with st.chat_message("assistant"):
        response_text = st.write_stream(
            simulate_streaming(bot_reply)
        )

    st.session_state.messages.append(
        {"role": "assistant", "content": response_text}
    )
