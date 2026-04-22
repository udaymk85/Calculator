# import google.genai as genai

# API_KEY = "AIzaSyDO6NTGRg4NKdNd5FekrUzgbZ_DT6Y9P3M"
# genai.configure(api_key=API_KEY)

# model = genai.GenerativeModel("gemini-2.0-Pro")
# chat = model.start_chat()

# print ("Chat with Gemini! Type 'exit' to quit.")
# while True:
#     user_input = input("You: ")
#     if user_input.lower() == 'exit':
#         break
#     response = chat.send_message(user_input)
#     print("Gemini:",response.text)


from google.generativeai import Client

client = Client(api_key="YOUR_API_KEY")

chat = client.chats.start(model="gemini-2.0-pro")

print("Chat with Gemini! Type 'exit' to quit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        break
    response = chat.send_message(user_input)
    print("Gemini:", response.text)
