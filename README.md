🤖 Chatbot-using-python

A simple and efficient Python-based chatbot that suggests medications based on user symptoms. This project demonstrates how to use basic Python data structures like dictionaries and sets to build an interactive health-related tool.
🚀 Key Features

    Symptom Mapping: Recognizes specific symptoms (like headache, fever, cough) from user input.

    Medicine Suggestions: Recommends appropriate over-the-counter medicines based on the detected symptoms.

    Condition Analysis: Identifies potential conditions (e.g., Common Cold, Flu) when multiple symptoms are reported together.

    Set Logic: Uses Python sets to ensure that duplicate medicine names are not displayed in the output.

    Interactive Interface: A continuous command-line interface that allows users to chat until they type "bye".

🛠 Technical Implementation

    Dictionaries: To store the mapping between symptoms and medicines.

    Frozensets: Used as keys in the conditions dictionary to check for combinations of symptoms.

    Input Processing: Converts user input to lowercase to ensure matching works regardless of capitalization.

    Subset Checking: Uses .issubset() to verify if the symptoms for a specific condition are present in the user's input.

📝 How to Use

    Make sure you have Python 3.x installed.

    Download or clone this repository.

    Run the main script:
    Bash

    python main.py

    Enter your symptoms when prompted (e.g., "I have a cough and fever").

    The chatbot will provide a list of medicines and potential conditions.

    Type "bye" to exit the program.

⚠️ Disclaimer

This project is for educational purposes only. The medicine recommendations provided are based on a predefined script and should not be used as professional medical advice. Always consult a doctor for any health concerns.
