import requests,json
def emotion_detector(input):
    url= 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    header= {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myobj= { "raw_document": { "text": input } }
    response=requests.post(url,json=myobj,headers=header)
    code=response.status_code
    formatted=json.loads(response.text)
    scores=[]
    anger_score={'value':formatted['emotionPredictions'][0]['emotion']['anger'] if code!=400 else None,'name':'anger'}
    disgust_score={'value':formatted['emotionPredictions'][0]['emotion']['disgust'] if code!=400 else None,'name':'disgust'}
    fear_score={'value':formatted['emotionPredictions'][0]['emotion']['fear'] if code!=400 else None,'name':'fear'}
    joy_score={'value':formatted['emotionPredictions'][0]['emotion']['joy'] if code!=400 else None,'name':'joy'}
    sadness_score={'value':formatted['emotionPredictions'][0]['emotion']['sadness'] if code!=400 else None,'name':'sadness'}
    scores.append(anger_score)
    scores.append(disgust_score)
    scores.append(fear_score)
    scores.append(joy_score)
    scores.append(sadness_score)
    max=scores[0]['value']
    max_name=scores[0]['name']
    if code!=400:
        for score in scores:
            if score['value']>max:
                max=score['value']
                max_name=score['name']
    dominant_emotion_name=max_name if code!=400 else None
    return {
        'anger': anger_score['value'],
        'disgust': disgust_score['value'],
        'fear': fear_score['value'],
        'joy': joy_score['value'],
        'sadness': sadness_score['value'],
        'dominant_emotion':dominant_emotion_name 
    }




   
