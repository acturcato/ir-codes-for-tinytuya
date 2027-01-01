# ir-codes-for-tinytuya 'Get HeadKey From Brand And Model' Example
# -*- coding: utf-8 -*-
"""
 Example key and button-sending script using the community-contributed Python module for Tuya WiFi smart universal remote control simulators and database from 'pyhvac' library.

 Author: acturcato (https://github.com/acturcato)
 Date: 2027-01-01
 
 For more information see:
 https://github.com/frawau/pyhvac
 https://github.com/jasonacox/tinytuya/blob/master/examples/Contrib/IRRemoteControlDevice-basic-sending-example.py

"""
from pyhvac import registry
from pyhvac.state import HvacState

import tinytuya
from tinytuya.Contrib import IRRemoteControlDevice

# List available Brands
print(registry.brands())
#quit()

# List available Models (by brand)
print(registry.models("Midea"))
#print(registry.models("Daikin"))
#quit()

# Set Device (brand, model)
device = registry.get_device("Midea", "COOLIX protocol")         # Midea with Coolix protocol
#device = registry.get_device("Daikin", "DAIKIN216 protocol")    # Daikin with Daikin126 protocol
#device = registry.get_device("Samsung", "SAMSUNG_AC protocol")  # Samsung with Samsung AC protocol
#device = registry.get_device("Electra", "ELECTRA_AC protocol")  # Elgin with Electra AC protocol
#device = registry.get_device("Teknopoint", "GZ-055B-E1'")       # Elgin with Teknopoint protocol

# Get device capabilities
caps = device.capabilities

# List supported Modes
print(caps.modes)           # ("auto", "cool", "dry", ...)
# List supported Min. Temp.
print(caps.temperature.min)
# List supported Max. Temp.
print(caps.temperature.max) # the setpoint range, °C
# List supported Fan values
print(caps.fan.values)
print(caps.fan.labels)      # canonical values and their labels
#List supported Vertical Swing
print(caps.swing_v)
#List supported horizontal Swing
print(caps.swing_h)         # Choice or None
#List additional features
print(caps.features)        # {"powerful": Choice, ...}

# Set command to send
command = device.encode(None, HvacState(True, "cool", 21.0, fan="auto"))                                    # Mode: 'cool' Temp: 21ºC Fan: 'auto'
#command = device.encode(None, HvacState(True, "cool", 23.0, fan="auto", swing_v="swing", swing_h="swing")) # Mode: 'cool' Temp: 23ºC Fan: 'auto' Swing Vertical and Horizontal ON
#command = device.encode(None, HvacState(True, "cool", 25.0, fan="1"))                                      # Mode: 'cool' Temp: 25ºC Fan: 'low'
#command = device.encode(None, HvacState(False, "cool", 25.0))                                              # Mode: 'off'

# Show RAW packet (debug)
#packet_raw = to_raw(command.signal)  # send it with IR-Blaster
#print(packet_raw)

# Get 'pulses' array
pulses = command.signal.pulses
#print(pulses)  #debug

# Get the 'head/key' pair
headkey = IRRemoteControlDevice.pulses_to_head_key(pulses)
#print(headkey)  #debug
if headkey:
    head, key = headkey

# Convert to 'Base64' format
b64 = IRRemoteControlDevice.pulses_to_base64(pulses)
#print(b64)  #debug

# Set the IR device
ir_device = IRRemoteControlDevice(dev_id = 'eb...j', address = '192.168.x.y', local_key = 'H...ec', version = 3.5, control_type = 1, persist = False)

## Option 1: Send command from 'Base64' format
ir_device.send_button(b64)

## Option 2: Send command from 'head/key' pair
ir_device.send_key(head, key)
