import streamlit as st
import asyncio
from edge_tts import Communicate
import os

st.title("AI မြန်မာစာ ဖတ်ခိုင်းမယ်")

# စာရိုက်ရန်
text_data = st.text_area("စာသားကို ဤနေရာတွင် ရိုက်ထည့်ပါ", height=150)

# အသံရွေးချယ်ရန်
voice_option = st.selectbox("အသံရှင် ရွေးချယ်ပါ", ["နီလာ", "သီဟ"])

voice_mapping = {
    "နီလာ": "my-MM-NilarNeural",
    "သီဟ": "my-MM-ThihaNeural"
}

# အသံဖန်တီးခြင်း
async def generate_voice(text, voice_code):
    communicate = Communicate(text, voice_code)
    await communicate.save("output.mp3")

if st.button("အသံဖန်တီးမည်"):
    if not text_data:
        st.warning("စာသားရိုက်ပေးပါဦး!")
    else:
        with st.spinner('အသံဖိုင် စတင်ဖန်တီးနေပါပြီ...'):
            asyncio.run(generate_voice(text_data, voice_mapping[voice_option]))
            st.audio("output.mp3")
            # အလုပ်ပြီးရင် ဖိုင်ကို ဖျက်ပေးပါ
            if os.path.exists("output.mp3"):
                os.remove("output.mp3")