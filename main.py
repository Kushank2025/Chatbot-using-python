# Chatbot V4 - Medicine Helper

symptoms = {
    "headache":"Panadol",
    "fever":"Paracetamol",
    "cough":"Cough Syrup",
    "allergy":"Antihistamine",
    "constipation":"Laxative",
    "bodyache": "Ibuprofen",
    "sore throat": "Citrizen",
    "stomach pain": "Antacid",
    "runny nose": "Antihistamine",
    "diarrhea": "ORS Solution",
    "gastric": "Digene"
    }

conditions = {
    frozenset(["headache","fever","bodyache"]):"Common Cold",
    frozenset(["fever","cough","sore throat"]): "Flu",
    frozenset(["stomach pain","diarrhea"]): "Food Poisoning"
    }

while True:
    ui = input("You: ").lower()

    # Exit Condition
    if "bye" in ui:
        print("MedBot: Goodbye! Take care")
        break

    # Check if user mentioned any symtoms
    found_symptoms = []
    prescribed = [] 

    for symptom, medicine in symptoms.items():
        if symptom in ui:
            found_symptoms.append(symptom)
            prescribed.append(medicine)

    if found_symptoms:
        print("Bot: Based on your symptoms, you can take: ",",".join(prescribed))

        # check if they match with a known condition
        for condition_symptoms, condition_name in conditions.items():
            if condition_symptoms.issubset(set(found_symptoms)):
                print(f"Bot: But it looks like you have a  {condition_name}. please meet the doctor if you have these conditions for mare than 2 days")
                break

    else:
        print("Bot: Let's call the doctor, i don't have medicine for the symptoms")
