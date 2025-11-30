import paho.mqtt.client as mqtt
import json

broker = "broker.hivemq.com"
topic = "faculdade/projeto/temp_sala"

def on_connect(client, userdata, flags, rc):
    print("Conectado ao Broker com código: "+str(rc))
    client.subscribe(topic)

def on_message(client, userdata, msg):
    mensagem = str(msg.payload.decode("utf-8"))
    dados = json.loads(mensagem)
    
    temp = dados['temp']
    print(f"Recebido do Sensor 1: {temp}°C")

    if temp > 30.0:
        print(">>> ALERTA: SUPERAQUECIMENTO! <<<")
    print("-" * 20)

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

print("Aguardando dados...")
client.connect(broker, 1883, 60)
client.loop_forever()