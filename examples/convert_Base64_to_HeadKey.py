# ir-codes-for-tinytuya "Convert Base64 to HeadKey' Example
# -*- coding: utf-8 -*-
"""
 Example key and button-sending scripts using the community-contributed Python module for Tuya WiFi smart universal remote control simulators and database from SmartIR library.

 Author: acturcato (https://github.com/acturcato)
 Date: 2027-01-01
 
 For more information see:
 https://github.com/jasonacox/tinytuya/blob/master/examples/Contrib/IRRemoteControlDevice-ircode-converting-example.py

"""
from tinytuya.Contrib import IRRemoteControlDevice

def convert_b64_to_head_key(b64):
    pulses = IRRemoteControlDevice.base64_to_pulses(b64)
    headkey = IRRemoteControlDevice.pulses_to_head_key(pulses)

    if headkey:
        head, key = headkey    
    return head, key

# Example
b64 = "5BDkECACUgYgAiACIAJSBiACUgYgAiACIAIgAiACUgYgAiACIAIgAiACUgYgAiACIAIgAiACUgYgAlIGIAIgAiACUgYgAiACIAJSBiACUgYgAlIGIAJSBiACIAIgAlIGIAJSBiACUgYgAiACIAIgAiACIAIgAiACIAJSBiACIAIgAiACIAJSBiACUgYgAlIGIAIgAiACIAIgAiACIAIgAiACIAIgAiACIAIgAiACIAIgAlIGIAJSBiACUgYgAlIGIAJSBiACBBTkEOQQIAJSBiACIAIgAlIGIAJSBiACIAIgAiACIAJSBiACIAIgAiACIAJSBiACIAIgAiACIAJSBiACUgYgAiACIAJSBiACIAIgAlIGIAJSBiACUgYgAlIGIAIgAiACUgYgAlIGIAJSBiACIAIgAiACIAIgAiACIAIgAlIGIAIgAiACIAIgAlIGIAJSBiACUgYgAiACIAIgAiACIAIgAiACIAIgAiACIAIgAiACIAIgAiACUgYgAlIGIAJSBiACUgYgAlIGIALQ+w=="
head, key = convert_b64_to_head_key(b64)

# Print results (debug)
print(b64)
print(head)
print(key)


# Send command (OPTIONAL)
# IR-Blaster (Tuya device) parameters
ir_device = IRRemoteControlDevice(dev_id = 'eb...j', address = '192.168.x.y', local_key = 'H...ec', version = 3.5, control_type = 1, persist = False)

# from 'Base64' code (direct)
ir_device.send_button(b64)

# or from 'head/key' pair
ir_device.send_key(head, key)
