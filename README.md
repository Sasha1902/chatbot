a) Architektur des Chatbots
1. Gesamtarchitektur

		Der Chatbot besteht aus fünf Hauptkomponenten:
			1) Input-Verarbeitung
			2)Intent-Recognition
			3)Entity-Extraktion
			4)Kontextverwaltung
			5)Response-Generierung
			
2. Komponentenbeschreibung
	1-Input-Verarbeitung
	.Nimmt Benutzereingaben entgegen.
	.Normalisiert Text (z. B. Umwandlung in Kleinbuchstaben).
	.Übergibt den Text an Intent-Recognition und Entity-Extraktion.

	2-Intent-Recognition
	.Erkennt die Absicht (Intent) des Benutzers.
	.Verwendet ein Keyword-Mapping.
	.Beispiel-Intents: greeting, goodbye, book_table, unknown

	Funktionsweise:
	Der Text wird auf bestimmte Schlüsselwörter überprüft.
	Wird ein Keyword gefunden, wird der entsprechende Intent zurückgegeben.
	
	3-Entity-Extraktion
	.Extrahiert relevante Informationen aus dem Text.
	.Verwendet reguläre Ausdrücke (Regex).
	.Beispiel-Entities: date, time, people
	.Input Beispiel: 'Ich möchte am 27.02.2026 um 18:30 für 2 Personen reservieren'
		Erkannte Entities: 
		{
			"date": "27.02.2026",
			"time": "18:30",
			"people": "2"
		}
		
	4-Kontextverwaltung
	Speichert:
		.aktuellen Intent
		.extrahierte Entities
		.fehlende Informationen

	Zweck:
		.Ermöglicht Mehrturn-Dialoge
		.Speichert Informationen über mehrere Eingaben hinweg
		.Generiert kontextabhängige Antworten
		
	Beispiel:
	.Benutzer nennt erst Datum
	.Danach Uhrzeit
	.Danach Personenzahl
	.Der Chatbot kombiniert alles zur finalen Antwort
	
	5-Response-Generator
	.Nutzt: Intent, Entities, aktuellen Kontext
	.Generiert passende Antwort
	.Fordert fehlende Informationen an
    
b) Implementierung: Intent-Recognition
	Die Intent-Erkennung erfolgt über ein Dictionary mit Keyword-Mapping:
			self.intent_keywords = {
			"greeting": ["hallo", "hi", "hey"],
			"goodbye": ["tschüss", "bye", "auf wiedersehen"],
			"book_table": ["reservieren", "buchen", "tisch"]
			}

c) Implementierung: Entity-Extraktion
	Verwendung von regulären Ausdrücken für:
		.Datum: 27.02.2026
		.Uhrzeit: 18:30 oder 18 Uhr
		.Personenanzahl: 2 Personen

d)Implementierung: Kontextverwaltung
	Der Kontext wird als Dictionary gespeichert:
			self.context = {
				"current_intent": None,
				"entities": {}
			}
