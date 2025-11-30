import paho.mqtt.client as mqtt
import time
import random
import json

# Configurações do Broker (usaremos um público para teste)
broker = "broker.hivemq.com"
port = 1883
topic = "faculdade/projeto/temp_sala"

client = mqtt.Client()

try:
    client.connect(broker, port)
    print(f"Conectado ao broker: {broker}")

    while True:
        temperatura = round(random.uniform(20.0, 35.0), 2)
        
        payload = json.dumps({"sensor_id": 1, "temp": temperatura, "status": "ativo"})
        
        client.publish(topic, payload)
        print(f"Enviado: {payload} para o tópico {topic}")
        
        time.sleep(2)

except Exception as e:
    print(f"Erro: {e}")