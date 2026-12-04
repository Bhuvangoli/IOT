import paho.mqtt.client as mqtt

topic = "raspberrypi/iot"

def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT Broker")

    client.subscribe(topic)

    client.publish(topic, "Hello from Raspberry Pi!")

def on_message(client, userdata, msg):
    print("Topic:", msg.topic)
    print("Received Message:", msg.payload.decode())

client = mqtt.Client()

client.on_connect = on_connect
client.on_message = on_message

client.connect("broker.hivemq.com", 1883, 60)

print("MQTT Communication Started")

client.loop_forever()