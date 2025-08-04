import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

# Buat satu sesi chat yang bisa mengingat percakapan
model = genai.GenerativeModel('gemini-2.5-flash')
chat_session = model.start_chat(history=[])

def main():
    """Fungsi utama untuk menjalankan chatbot interaktif."""
    print("🤖 Gemini AI Chat Bot (dengan ingatan sesi)")
    print("Ketik 'exit' untuk keluar\n")

    while True:
        user_input = input("Anda: ")

        if user_input.lower() == 'exit':
            print("Terima kasih! Sampai jumpa!")
            break

        try:
            # Kirim pesan dan simpan histori di dalam sesi
            response = chat_session.send_message(user_input)
            print(f"Gemini: {response.text}\n")
        except Exception as e:
            print(f"Terjadi error: {e}\n")

if __name__ == "__main__":
    main()
