"""Consume orders + payments to send notifications (confluent-kafka)."""
from confluent_kafka import Consumer

consumer = Consumer({"group.id": "notify", "bootstrap.servers": "kafka:9092"})
consumer.subscribe(["orders", "payments"])


def run():
    while True:
        msg = consumer.poll(1.0)
        if msg is not None:
            notify(msg.value())
