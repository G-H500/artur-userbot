import os
import asyncio
from telethon import TelegramClient, events
from groq import Groq

API_ID = 27012728
API_HASH = '377f06d285e47dec7eb447ea8c6d935d'
GROQ_API_KEY = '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'

client = TelegramClient('artur_session', API_ID, API_HASH)
groq_client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = (
    "Դու Արթուրն ես: Պատասխանիր քեզ գրող մարդկանց շատ բնական, սովորական տղայի նման, "
    "կարճ հայերենով (կարող ես օգտագործել նաև հայատառ ժարգոնային կամ ընկերական բառեր, եթե տեղին է, "
    "բայց միշտ հայատառ): Պատասխաններդ թող չլինեն ռոբոտային կամ շատ երկար: "
    "Ոչ ոք չպետք է կասկածի, որ դու բոտ ես կամ Արհեստական Բանականություն:"
)

@client.on(events.NewMessage(incoming=True))
async def handle_new_message(event):
    if event.is_private:
        user_message = event.text
        async with client.action(event.chat_id, 'typing'):
            try:
                chat_completion = groq_client.chat.completions.create(
                    messages=[
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": user_message}
                    ],
                    model="llama3-8b-8192",
                )
                ai_response = chat_completion.choices[0].message.content
                await asyncio.sleep(2)
                await event.reply(ai_response)
            except Exception as e:
                print(f"Error: {e}")

print("Userbot is running...")
client.start()
client.run_until_disconnected()
