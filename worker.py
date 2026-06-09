from openai import OpenAI
import requests

openai_client = OpenAI()



def speech_to_text(audio_binary):

	# Set up Watson Speech-to-Text HTTP Api url
	base_url = 'https://sn-watson-stt.labs.skills.network'
	api_url = base_url+'/speech-to-text/api/v1/recognize'

	# Set up parameters for our HTTP request
	params = {
		'model': 'en-US_Multimedia',
	}

	# Set up the body of our HTTP request
	body = audio_binary

	# Send a HTTP Post request
	response = requests.post(api_url, params=params, data=audio_binary).json()

	# Parse the response to get our transcribed text
	text = 'null'
	while bool(response.get('results')):
		print('speech to text response:', response)
		text = response.get('results').pop().get('alternatives').pop().get('transcript')
		print('recognised text: ', text)
		return text



def text_to_speech(text, voice=""):
	# Einrichten der Watson Text-to-Speech HTTP Api-URL
	base_url = 'https://sn-watson-stt.labs.skills.network'
    api_url = base_url + '/text-to-speech/api/v1/synthesize?output=output_text.wav'

	# Hinzufügen des Sprachparameters in api_url, wenn der Benutzer eine bevorzugte Stimme ausgewählt hat
	if voice != "" and voice != "default":
        api_url += "&voice=" + voice

	# Setzen der Header für unsere HTTP-Anfrage
    headers = {
        'Accept': 'audio/wav',
        'Content-Type': 'application/json',
    }

	# Setzen des Körpers unserer HTTP-Anfrage
    json_data = {
        'text': text,
    }

	# Senden einer HTTP-Post-Anfrage an den Watson Text-to-Speech-Dienst
    response = requests.post(api_url, headers=headers, json=json_data)
    print('text to speech response:', response)
    return response.content



def openai_process_message(user_message):
    # Setze den Prompt für die OpenAI API
    prompt = "Agieren Sie wie ein persönlicher Assistent. Sie können auf Fragen antworten, Sätze übersetzen, Nachrichten zusammenfassen und Empfehlungen geben. Halten Sie die Antworten kurz - maximal 2 bis 3 Sätze."
    # Rufe die OpenAI API auf, um unseren Prompt zu verarbeiten
    openai_response = openai_client.chat.completions.create(
        model="gpt-5-nano", 
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": user_message}
        ],
        max_completion_tokens=1000
    )
    print("openai response:", openai_response)
    # Analysiere die Antwort, um die Antwortnachricht für unseren Prompt zu erhalten
    response_text = openai_response.choices[0].message.content
    return response_text

