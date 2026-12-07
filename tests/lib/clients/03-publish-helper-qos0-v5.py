import os

import paho.mqtt.client
import paho.mqtt.publish
from paho.mqtt.packettypes import PacketTypes
from paho.mqtt.properties import Properties
from tests.paho_test import get_test_server_port, wait_for_keyboard_interrupt

mode = os.environ.get("PAHO_TEST_PUBLISH_MODE", "legacy")
properties = Properties(PacketTypes.PUBLISH)
properties.ContentType = "text/plain"
properties.MessageExpiryInterval = 60

with wait_for_keyboard_interrupt():
    if mode == "multiple":
        paho.mqtt.publish.multiple(
            [
                {"topic": "pub/qos0/test", "payload": "message", "properties": properties},
                {"topic": "pub/qos0/test", "payload": "next"},
            ],
            hostname="localhost",
            port=get_test_server_port(),
            client_id="publish-helper-qos0-test",
            protocol=paho.mqtt.client.MQTTv5,
        )
    else:
        kwargs = {"properties": properties} if mode == "single" else {}
        paho.mqtt.publish.single(
            "pub/qos0/test",
            "message",
            qos=0,
            hostname="localhost",
            port=get_test_server_port(),
            client_id="publish-helper-qos0-test",
            protocol=paho.mqtt.client.MQTTv5,
            **kwargs,
        )
