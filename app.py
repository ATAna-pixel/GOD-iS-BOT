import streamlit as st
import time

# 1. ตั้งค่าหน้าตาของเว็บแอปพลิเคชัน
st.set_page_config(page_title="Athena Cafe", page_icon="☕")
st.title("☕ Athena Cafe by คิมมินแจ้")
st.caption("ระบบตอบกลับอัตโนมัติ ยินดีให้บริการครับ")

# 2. ตั้งค่าคำถาม-คำตอบ (ดักจับคำสำคัญจากประโยคที่ผู้ใช้พิมพ์)
FAQ_RESPONSES = {
    "เปิด": "ร้าน Athena Cafe เปิดให้บริการทุกวัน ตั้งแต่ 07:30 น. - 18:00 น. ครับ แวะมาจิบกาแฟยามเช้ากันได้เลย ☕",
    "โปร": "ตอนนี้มีโปรโมชันพิเศษ! ซื้อเครื่องดื่มเมนูเย็นหรือปั่น 2 แก้ว แถมฟรีครัวซองต์เนยสด 1 ชิ้นทันทีครับ ถึงสิ้นเดือนนี้เท่านั้น 🥐",
    "ไหน": "ร้านตั้งอยู่ใจกลางอำเภอเดชอุดมครับ เยื้องๆ กับสวนสาธารณะ สังเกตตึกสไตล์มินิมอลสีขาวกระจกใสได้เลยครับ 📍",
    "เดลิเวอรี": "ทางร้านมีบริการจัดส่งเดลิเวอรีผ่าน Grab และ Line Man ครับ ส่งฟรีในระยะ 5 กิโลเมตร หรือทักแชตเพจร้านเพื่อสั่งตรงได้เลยครับ 🛵",
    "ส่ง": "ทางร้านมีบริการจัดส่งเดลิเวอรีผ่าน Grab และ Line Man ครับ ส่งฟรีในระยะ 5 กิโลเมตร หรือทักแชตเพจร้านเพื่อสั่งตรงได้เลยครับ 🛵",
    "ครูแจ้": "สวัสดีครับ ผมแจ้ คนหล่อหน้าตาดี ตัวตึงสายคอนเท้น" # (Key ลับ บังคับตอบตามนี้เป๊ะๆ)
}

# 3. สร้างระบบจดจำประวัติการแชต
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "สวัสดีครับ ยินดีต้อนรับสู่ Athena Cafe! 🍵 สอบถามเวลาเปิดปิด โปรโมชัน พิกัดร้าน หรือการจัดส่ง ทักถามบอตได้เลยครับ"}
    ]

# แสดงประวัติแชตเก่า
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 4. ฟังก์ชันทำเอฟเฟกต์ค่อยๆ พิมพ์ตอบกลับ (Streaming)
def simulate_streaming(text):
    for char in text:
        yield char
        time.sleep(0.02) # ความเร็วในการพิมพ์

# 5. รับข้อความจากผู้ใช้
if prompt := st.chat_input("พิมพ์คำถามของคุณที่นี่... (เช่น ร้านเปิดกี่โมง, มีโปรอะไรบ้าง)"):
    
    # แสดงข้อความของผู้ใช้
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 6. ค้นหาคำตอบจากคำสำคัญ (Keyword Matching)
    # คำตอบเริ่มต้น (กรณีที่พิมพ์มาแล้วไม่ตรงกับ Keyword ด้านบน)
    bot_reply = "ไม่เข้าใจในคำถามนะครับ โปรดถามใหม่นะจะ"
    
    for keyword, response in FAQ_RESPONSES.items():
        # ถ้าคำสำคัญ (เช่น "เปิด", "โปร", "ไหน") อยู่ในประโยคที่ผู้ใช้พิมพ์มา ให้ดึงคำตอบนั้นไปใช้
        if keyword in prompt:
            bot_reply = response
            break # เจอคำตอบแล้วให้หยุดค้นหา

    # 7. แสดงข้อความของ AI พร้อมเอฟเฟกต์พิมพ์
    with st.chat_message("assistant"):
        response_text = st.write_stream(simulate_streaming(bot_reply))
        
    # บันทึกคำตอบของ AI ลงในประวัติแชต
    st.session_state.messages.append({"role": "assistant", "content": response_text})
