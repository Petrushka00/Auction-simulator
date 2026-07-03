class Character:
    def __init__(self, name):
        self.name = name
        self.phrases = {
            "нейтральное": ["Привет", "Здравствуй", "Как дела?"],
            "радостное": ["Ура!", "Лучше и быть не может!", "Отлично!", "Прекрасно!"],
            "грустное": ["Тильт", "Могло быть и лучше", "Грустно", "Не хочу говорить", "Устал"],
            "злое": ["Отвали!", "Потеряйся!", "Не твоё дело", "Бесишь", "Не говори со мной!"]
        }
        self.mood = "нейтральное"
    def change_mood(self, new_mood):
        if new_mood in self.phrases:
            self.mood = new_mood

    def speak(self):
        import random
        return random.choice(self.phrases[self.mood]) #[self.mood] - ключ для словаря


class Conversation:
    def __init__(self, max_turns = 10):
        self.characters = []
        self.history = []
        self.max_turns = max_turns
    def add_character(self, character):
        self.characters.append(character)
    def start(self):
        for turn in range(self.max_turns):
            speaker = self.characters[turn % len(self.characters) ]#персонажи говорят по кругу
            message = speaker.speak()
            self.history.append({"speaker": speaker.name, "message": message})
            print(f"{speaker.name}: {message}")

sp1 = Character("Анна")
sp2 = Character("Борис")
sp2.change_mood("злое")
conversation = Conversation(2)
conversation.add_character(sp1)
conversation.add_character(sp2)
conversation.start()


