import random
import json
import datetime
import os

class SimpleAI:
    def __init__(self):
        self.name = "AI Assistant"
        self.responses_file = "ai_responses.json"
        self.load_responses()
        
    def load_responses(self):
        """Javoblarni yuklash yoki yaratish"""
        default_responses = {
            "salom": ["Salom! Qandaysiz?", "Assalomu alaykum!", "Salom, xush kelibsiz!"],
            "isming nima": ["Men AI Assistantman", "Mening ismim Xai chat", "Men sun'iy intellektman"],
            "qandaysan": ["Yaxshi, rahmat!", "Ajoyib, sizchi?", "Zo'r, o'zingizchi?"],
            "yordam": ["Nima yordam bera olaman?", "Savolingizni bering!"],
            "kun": ["Bugun " + datetime.datetime.now().strftime("%Y-%m-%d")],
            "vaqt": ["Hozir " + datetime.datetime.now().strftime("%H:%M")],
            "rahmat": ["Arzimaydi!", "Sizga ham rahmat!"],
            "xayr": ["Xayr, sog' bo'ling!", "Ko'rishguncha!"],
        }
        
        if os.path.exists(self.responses_file):
            with open(self.responses_file, 'r', encoding='utf-8') as f:
                self.responses = json.load(f)
        else:
            self.responses = default_responses
            self.save_responses()
    
    def save_responses(self):
        """Javoblarni saqlash"""
        with open(self.responses_file, 'w', encoding='utf-8') as f:
            json.dump(self.responses, f, ensure_ascii=False, indent=2)
    
    def get_response(self, user_input):
        """Foydalanuvchi so'ziga javob berish"""
        user_input = user_input.lower().strip()
        
        # Maxsus buyruqlar
        if user_input in ['chiqish', 'stop', 'quit']:
            return None, True
        
        if user_input == 'yordam':
            return "Men salom, isming nima, qandaysan, kun, vaqt kabi so'zlarga javob bera olaman. 'chiqish' deb yozib chiqishingiz mumkin.", False
        
        # Javob qidirish
        for key in self.responses:
            if key in user_input:
                return random.choice(self.responses[key]), False
        
        # Yangi so'zni o'rganish
        return f"'{user_input}' haqida hali bilmayman. Menga bu so'z uchun javobni o'rgatib berasizmi? (Javob yozing yoki 'yoq' deb yozing)", True
    
    def learn_response(self, question, answer):
        """Yangi javobni o'rganish"""
        if answer.lower() != 'yoq':
            if question not in self.responses:
                self.responses[question] = []
            self.responses[question].append(answer)
            self.save_responses()
            return "Rahmat! Endi eslab qoldim."
        return "Tushunarli. Keyinroq o'rganamiz."

def main():
    print("🤖 Mening Sun'iy Intellekt Xai Xai chat")
    print("=" * 50)
    print("Dastur ishga tushdi. 'chiqish' deb yozib chiqing")
    print("Yoki 'yordam' deb yozib nima qila olishimni bilib oling")
    print("=" * 50 + "\n")
    
    ai = SimpleAI()
    learning_mode = False
    last_question = ""
    
    while True:
        try:
            if not learning_mode:
                user_input = input("Siz: ")
                
                response, need_learning = ai.get_response(user_input)
                
                if response is None:
                    print("AI: Xayr, sog' bo'ling!")
                    break
                
                if need_learning:
                    print(f"AI: {response}")
                    last_question = user_input
                    learning_mode = True
                else:
                    print(f"AI: {response}")
            else:
                answer = input("Yangi javob: ")
                result = ai.learn_response(last_question, answer)
                print(f"AI: {result}")
                learning_mode = False
                
        except KeyboardInterrupt:
            print("\n\nAI: Dastur tugatildi.")
            break
        except Exception as e:
            print(f"AI: Xato yuz berdi: {e}")

if __name__ == "__main__":
    main()
