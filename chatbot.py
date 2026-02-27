import re

class SimpleChatbot:

    def __init__(self):
        # Kontextspeicher
        self.context = {
            "current_intent": None,
            "entities": {}
        }

        # Intent-Keyword-Mapping
        self.intent_keywords = {
            "greeting": ["hallo", "hi", "hey"],
            "goodbye": ["tschüss", "bye", "auf wiedersehen"],
            "book_table": ["reservieren", "buchen", "tisch"]
        }

    # -------------------------------------------------
    
    # Intent Recognition
  
    def recognize_intent(self, text):
        text = text.lower()

        for intent, keywords in self.intent_keywords.items():
            for keyword in keywords:
                if keyword in text:
                    return intent

        return "unknown"

    # -------------------------------------------------

    # Entity Extraction
    
    def extract_entities(self, text):
        entities = {}

        # Uhrzeit erkennen (18:30 oder 18 Uhr)
        time_match = re.search(r'(\d{1,2}:\d{2}|\d{1,2}\s?uhr)', text.lower())
        if time_match:
            entities["time"] = time_match.group()

        # Datum erkennen (27.02.2026 oder 27.02)
        date_match = re.search(r'(\d{1,2}\.\d{1,2}\.\d{2,4}|\d{1,2}\.\d{1,2}\.)', text)
        if date_match:
            entities["date"] = date_match.group()

        # Personenanzahl erkennen (2 Personen)
        people_match = re.search(r'(\d+)\s?(personen|leute|gäste)', text.lower())
        if people_match:
            entities["people"] = people_match.group(1)

        return entities

    # -------------------------------------------------

    # Kontext aktualisieren
   
    def update_context(self, intent, entities):
        if intent != "unknown":
            self.context["current_intent"] = intent

        # Entities ergänzen oder überschreiben
        self.context["entities"].update(entities)

    # -------------------------------------------------

    # Antwort generieren
  
    def generate_response(self):
        intent = self.context["current_intent"]
        entities = self.context["entities"]

        if intent == "greeting":
            return "Hallo! Wie kann ich dir helfen?"

        elif intent == "goodbye":
            return "Auf Wiedersehen!"

        elif intent == "book_table":
            missing_info = []

            if "date" not in entities:
                missing_info.append("Datum")
            if "time" not in entities:
                missing_info.append("Uhrzeit")
            if "people" not in entities:
                missing_info.append("Personenzahl")

            if missing_info:
                return f"Für die Reservierung benötige ich noch: {', '.join(missing_info)}."
            else:
                return (f"Dein Tisch für {entities['people']} Personen "
                        f"am {entities['date']} um {entities['time']} "
                        f"wurde erfolgreich reserviert!")

        else:
            return "Das habe ich leider nicht verstanden."

    # -------------------------------------------------
    # Gesamtablauf
  
    def process_input(self, text):
        intent = self.recognize_intent(text)
        entities = self.extract_entities(text)
        self.update_context(intent, entities)
        return self.generate_response()


# -------------------------------------------------
# Chat starten

if __name__ == "__main__":
    bot = SimpleChatbot()

    print("Chatbot gestartet. Beenden mit 'exit'.")

    while True:
        user_input = input("Du: ")

        if user_input.lower() == "exit":
            print("Bot: Auf Wiedersehen!")
            break

        response = bot.process_input(user_input)
        print("Bot:", response)
