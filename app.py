import streamlit as st
import time

# ==========================
# ตั้งค่าหน้าเว็บ
# ==========================
st.set_page_config(page_title="Athena Cafe", page_icon="☕")

# โลโก้ร้าน
st.image("logo.png", width=220)

st.title("☕ Athena Cafe by คิมมินแจ้")
st.caption("ระบบตอบกลับอัตโนมัติ ยินดีให้บริการครับ")

# ==========================
# คำถาม-คำตอบ
# ==========================
FAQ_RESPONSES = {
    "เปิด": "ร้าน Athena Cafe เปิดให้บริการทุกวัน ตั้งแต่ 07:30 น. - 18:00 น. ครับ แวะมาจิบกาแฟยามเช้ากันได้เลย ☕",
    "โปร": "ตอนนี้มีโปรโมชันพิเศษ! ซื้อเครื่องดื่มเมนูเย็นหรือปั่น 2 แก้ว แถมฟรีครัวซองต์เนยสด 1 ชิ้นทันทีครับ 🥐",
    "ไหน": "ร้านตั้งอยู่ใจกลางอำเภอเดชอุดมครับ เยื้องๆ กับสวนสาธารณะ สังเกตตึกสไตล์มินิมอลสีขาวกระจกใสได้เลยครับ 📍",
    "ร้าน": "นี่คือหน้าร้าน Athena Cafe ครับ",
    "เมนู": "นี่คือเมนูแนะนำของร้านครับ ☕",
    "เดลิเวอรี": "ทางร้านมีบริการจัดส่งเดลิเวอรีผ่าน Grab และ Line Man ครับ 🛵",
    "ส่ง": "ทางร้านมีบริการจัดส่งเดลิเวอรีผ่าน Grab และ Line Man ครับ 🛵",
    "ครูแจ้": "สวัสดีครับ ผมแจ้ คนหล่อหน้าตาดี ตัวตึงสายคอนเท้น"
}

# ==========================
# ประวัติแชท
# ==========================
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "สวัสดีครับ ยินดีต้อนรับสู่ Athena Cafe 🍵\n\nสอบถามเวลาเปิดปิด โปรโมชัน เมนู พิกัดร้าน หรือการจัดส่งได้เลยครับ"
        }
    ]

# แสดงประวัติ
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==========================
# เอฟเฟกต์พิมพ์ข้อความ
# ==========================
def simulate_streaming(text):
    for char in text:
        yield char
        time.sleep(0.02)

# ==========================
# รับข้อความ
# ==========================
if prompt := st.chat_input("พิมพ์คำถามของคุณ..."):

    # แสดงข้อความผู้ใช้
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    # คำตอบเริ่มต้น
    bot_reply = "ไม่เข้าใจคำถามครับ กรุณาลองพิมพ์ใหม่ 😊"

    # ค้นหา Keyword
    for keyword, response in FAQ_RESPONSES.items():
        if keyword in prompt:
            bot_reply = response
            break

    # ==========================
    # ตอบกลับ
    # ==========================
    with st.chat_message("assistant"):

        response_text = st.write_stream(simulate_streaming(bot_reply))

        # แสดงรูปตามคำถาม
        if "ร้าน" in prompt or "ไหน" in prompt:
            st.image(
                "shop.jpg",
                caption="หน้าร้าน Athena Cafe",
                use_container_width=True
            )

        elif "เมนู" in prompt:
            st.image(
                "menu.jpg",
                caption="เมนูแนะนำ",
                use_container_width=True
            )

        elif "โปร" in prompt:
            st.image(
                "menu.jpg",
                caption="เมนูที่ร่วมโปรโมชั่น",
                use_container_width=True
            )

    # บันทึกข้อความ
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response_text
        }
    )
