
# # pairs = [
# #     ("Hi", "Hello! How can I help you today?"),
# #     ("How are you?", "I'm doing great, thank you! How about you?"),
# #     ("What is your name?", "I am a chatbot created by OpenAI."),
# #     ("Tell me a joke", "Why don’t skeletons fight each other? They don’t have the guts."),
# #     ("How old are you?", "I don't age, I'm a chatbot!"),
# #     ("Where do you live?", "I live on the internet!"),
# #     ("Goodbye", "Goodbye! Have a great day!"),
# #     ("What is your purpose?", "I am here to chat and help you with anything you need."),
# #     ("What is the weather like?", "I can't tell the weather, but I can help you find it online!"),
# #     ("Tell me a fun fact", "Did you know that honey never spoils? Archaeologists have found pots of honey in ancient tombs!")
# # ]

# # chatbot/chatbot_model.py
# import numpy as np
# from tensorflow.keras.models import Sequential, load_model
# from tensorflow.keras.layers import LSTM, Dense, Embedding
# from tensorflow.keras.preprocessing.text import Tokenizer
# from tensorflow.keras.preprocessing.sequence import pad_sequences
# from sklearn.preprocessing import LabelEncoder




# # forensic/chatbot_model.py
# import numpy as np
# from tensorflow.keras.preprocessing.text import Tokenizer
# from sklearn.preprocessing import LabelEncoder
# from tensorflow.keras.models import load_model
# # Chatbot dataset
# pairs = [
#     ("Hi", "Hello! How can I help you today?"),
#     ("How are you?", "I'm doing great, thank you! How about you?"),
#     ("What is your name?", "I am a chatbot created by OpenAI."),
#     ("Tell me a joke", "Why don’t skeletons fight each other? They don’t have the guts."),
#     ("How old are you?", "I don't age, I'm a chatbot!"),
#     ("Where do you live?", "I live on the internet!"),
#     ("Goodbye", "Goodbye! Have a great day!"),
#     ("What is your purpose?", "I am here to chat and help you with anything you need."),
#     ("What is the weather like?", "I can't tell the weather, but I can help you find it online!"),
#     ("Tell me a fun fact", "Did you know that honey never spoils? Archaeologists have found pots of honey in ancient tombs!")
# ]

# questions = [pair[0] for pair in pairs]
# answers = [pair[1] for pair in pairs]

# # Tokenizer and Label Encoder
# tokenizer = Tokenizer()
# encoder = LabelEncoder()
# tokenizer.fit_on_texts(questions)
# encoder.fit(answers)

# # Data Preprocessing
# max_len = 20
# X = tokenizer.texts_to_sequences(questions)
# y = encoder.transform(answers)
# X = pad_sequences(X, maxlen=max_len, padding='post')

# # Building the Model
# model = Sequential()
# model.add(Embedding(input_dim=len(tokenizer.word_index) + 1, output_dim=50, input_length=max_len))
# model.add(LSTM(100))
# model.add(Dense(100, activation='relu'))
# model.add(Dense(len(encoder.classes_), activation='softmax'))

# # Compile the model
# model.compile(loss='sparse_categorical_crossentropy', optimizer='adam', metrics=['accuracy'])

# # Train the model
# model.fit(X, y, epochs=200, batch_size=8)

# # Save the model
# model.save('model/chatbot_model.h5')  # Save the model here






# # Load the model
# model = load_model('model/chatbot_model.h5')  # Correct path to your model

# # Create a tokenizer and encoder (Ensure they are fitted with training data)
# tokenizer = Tokenizer()
# encoder = LabelEncoder()

# # Define the chatbot_response function
# def chatbot_response(input_text):
#     max_len = 20  # You can adjust this based on your model
#     # Tokenize input and convert to sequence
#     seq = tokenizer.texts_to_sequences([input_text])
#     padded_seq = pad_sequences(seq, maxlen=max_len, padding='post')
#     # Predict the response
#     pred = model.predict(padded_seq)
#     predicted_idx = np.argmax(pred, axis=1)
#     response = encoder.inverse_transform(predicted_idx)
#     return response[0]

# -----------------------------------------------------------------------------------------



import numpy as np
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import LSTM, Dense, Embedding
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from sklearn.preprocessing import LabelEncoder

# Chatbot dataset
pairs = [
    ("Hi", "Hello! How can I help you today?"),
    ("How are you?", "I'm doing great, thank you! How about you?"),
    ("What is your name?", "I am a chatbot created by OpenAI."),
    ("Tell me a joke", "Why don’t skeletons fight each other? They don’t have the guts."),
    ("How old are you?", "I don't age, I'm a chatbot!"),
    ("Where do you live?", "I live on the internet!"),
    ("Goodbye", "Goodbye! Have a great day!"),
    ("What is your purpose?", "I am here to chat and help you with anything you need."),
    ("What is the weather like?", "I can't tell the weather, but I can help you find it online!"),
    ("Tell me a fun fact", "Did you know that honey never spoils? Archaeologists have found pots of honey in ancient tombs!"),
 # Forensic Crime Questions
    ("What is forensic science?", "Forensic science is the application of scientific methods and techniques to investigate crimes and analyze evidence."),
    ("What types of evidence can be collected at a crime scene?", "Evidence can include fingerprints, DNA, blood samples, hair, fibers, weapons, and digital evidence."),
    ("How is DNA evidence collected?", "DNA evidence is collected using swabs, which are then sent to a laboratory for analysis."),
    ("What is the chain of custody?", "The chain of custody is the process of maintaining and documenting the handling of evidence to ensure its integrity."),
    ("What role do forensic experts play in a trial?", "Forensic experts analyze evidence and provide expert testimony regarding their findings in court."),
    ("What is a forensic autopsy?", "A forensic autopsy is an examination of a body after death to determine the cause and manner of death, often in criminal cases."),
    ("How is digital evidence collected?", "Digital evidence is collected from electronic devices, such as computers and smartphones, often requiring specialized tools and techniques."),
    ("What is ballistics?", "Ball istics is the study of firearms, ammunition, and the effects of projectiles, often used in criminal investigations to match bullets to specific weapons."),
    ("What is toxicology in forensic science?", "Toxicology is the study of the effects of drugs and poisons on the body, often used to determine if substances contributed to a person's death."),
    ("What is fingerprint analysis?", "Fingerprint analysis is the process of comparing the unique patterns of ridges and valleys on a person's fingers to identify individuals."),
    ("How reliable is forensic evidence?", "Forensic evidence can be highly reliable, but its accuracy depends on proper collection, analysis, and interpretation by qualified experts."),
    ("What is the role of a forensic psychologist?", "A forensic psychologist evaluates individuals involved in the legal system, often assessing competency, mental state, and risk of reoffending."),
    ("What is a crime scene investigation (CSI)?", "A crime scene investigation involves the collection and analysis of evidence from a crime scene to reconstruct events and identify suspects."),
    ("What is the importance of evidence preservation?", "Preserving evidence is crucial to maintaining its integrity and ensuring it can be used effectively in legal proceedings."),
    ("What are the ethical considerations in forensic science?", "Ethical considerations include ensuring accuracy, avoiding bias, and maintaining confidentiality while conducting investigations."),


    ("What is forensic anthropology?", "Forensic anthropology is the application of anthropology in a legal context, often involving the identification of human skeletal remains."),
    ("What is forensic odontology?", "Forensic odontology is the study of dental records and bite marks to identify individuals and analyze injuries."),
    ("What is forensic entomology?", "Forensic entomology is the use of insect life cycles to estimate the time of death in criminal investigations."),
    ("What is a forensic linguist?", "A forensic linguist analyzes language and communication patterns in legal contexts, often in cases of threats or authorship disputes."),
    ("What is the role of a forensic accountant?", "A forensic accountant investigates financial discrepancies and fraud, often providing expert testimony in court."),
    ("What is a cold case?", "A cold case is a criminal investigation that has not been solved after a significant amount of time, often reopened with new evidence or techniques."),
    ("What is the process of crime scene reconstruction?", "Crime scene reconstruction involves piecing together the events of a crime using evidence, witness statements, and expert analysis."),
    ("What are the different types of forensic evidence?", "Types of forensic evidence include biological evidence (like blood and DNA), physical evidence (like fingerprints and weapons), and digital evidence (like computer files)."),
    ("How do forensic scientists ensure the accuracy of their findings?", "Forensic scientists follow strict protocols for evidence collection, analysis, and documentation, often using peer review and validation methods."),
    ("What is the significance of forensic evidence in court?", "Forensic evidence can provide objective data that supports or contradicts witness testimony, helping to establish facts in a case."),
    ("What are the limitations of forensic science?", "Limitations include potential contamination of evidence, human error in analysis, and the evolving nature of scientific techniques.")
]


# Prepare data
questions = [pair[0] for pair in pairs]
answers = [pair[1] for pair in pairs]

# Tokenizer and Label Encoder
tokenizer = Tokenizer()
encoder = LabelEncoder()

# Fit the tokenizer and encoder on the questions and answers
tokenizer.fit_on_texts(questions)
encoder.fit(answers)

# Data Preprocessing
max_len = 20  # Maximum length for padding
X = tokenizer.texts_to_sequences(questions)
y = encoder.transform(answers)
X = pad_sequences(X, maxlen=max_len, padding='post')

# Build the model
model = Sequential()
model.add(Embedding(input_dim=len(tokenizer.word_index) + 1, output_dim=50, input_length=max_len))
model.add(LSTM(100))
model.add(Dense(100, activation='relu'))
model.add(Dense(len(encoder.classes_), activation='softmax'))

# Compile the model
model.compile(loss='sparse_categorical_crossentropy', optimizer='adam', metrics=['accuracy'])

# Train the model
model.fit(X, y, epochs=200, batch_size=8)

# Save the model
model.save('model/chatbot_model.h5')  # Ensure you save the model at this location

# Load the model
model = load_model('model/chatbot_model.h5')

# Define the chatbot_response function
def chatbot_response(input_text):
    max_len = 20  # Maximum length for padding
    # Tokenize the input and convert to sequence
    seq = tokenizer.texts_to_sequences([input_text])
    padded_seq = pad_sequences(seq, maxlen=max_len, padding='post')
    
    # Predict the response
    pred = model.predict(padded_seq)
    
    # Get the index of the predicted response
    predicted_idx = np.argmax(pred, axis=1)
    
    # Decode the index to the actual response text
    response = encoder.inverse_transform(predicted_idx)
    
    return response[0]

# Example of usage
input_text = "Tell me a joke"
response = chatbot_response(input_text)
print(f"Bot Response: {response}")
