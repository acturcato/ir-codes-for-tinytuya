# ir-codes-for-tinytuya "Send Command SmartIR' Example
# -*- coding: utf-8 -*-
"""
 Example key and button-sending scripts using the community-contributed Python module for Tuya WiFi smart universal remote control simulators and database from SmartIR library.

 Author: acturcato (https://github.com/acturcato)
 Date: 2027-01-01
 
 For more information see:
 https://github.com/smartHomeHub/SmartIR
 https://github.com/frawau/pyhvac
 https://github.com/jasonacox/tinytuya

"""
import base64
import json
from pyhvac.ir import formats
from tinytuya.Contrib import IRRemoteControlDevice

def get_headkey(broadlink) -> (str, str):
    # fix the packet
    broadlink_bytes = broadlink.encode()
    broadlink_ok = base64.b64decode(broadlink_bytes)
    #print(broadlink_ok) #debug

    # convert to 'pulses'
    pulses = formats.from_broadlink(broadlink_ok)
    #print(pulses) #debug

    # convert 'Pulses' into 'head/key' format
    headkey = IRRemoteControlDevice.pulses_to_head_key( pulses, freq=38 )
    if headkey:
        head, key = headkey
    
    #print(head) #debug
    #print(key)  #debug
    
    return head, key

def get_b64(broadlink) -> str:
    # fix the packet
    broadlink_bytes = broadlink.encode()
    broadlink_ok = base64.b64decode(broadlink_bytes)
    #print(broadlink_ok) #debug

    # convert to 'pulses'
    pulses = formats.from_broadlink(broadlink_ok)
    #print(pulses) #debug

    # convert 'Pulses' into 'Base64' format
    b64 = IRRemoteControlDevice.pulses_to_base64( pulses )
    #print(b64) #debug

    return b64

try:
    # from 'SmartIR' library (codes/climate/1388.json). Change here for your Model!
    with open('./SmartIR/codes/climate/1388.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
        #print(str(data))   #debug
        
        ### BROADLINK packet - OFF
        broadlink_OFF = data['commands']['off']
        #print(broadlink_OFF)   #debug

        # Get 'head/key' pair
        head_OFF, key_OFF = get_headkey(broadlink_OFF)
        
        # Get 'Base64' code
        b64_OFF = get_b64(broadlink_OFF)
        
        
        ### BROADLINK packet - ON COOL AUTO 21ºC
        broadlink_ON = data['commands']['cool']['auto']['21']
        #print(broadlink_ON)   #debug
        
        # Get 'head/key' pair
        head_ON, key_ON = get_headkey(broadlink_ON)

        # Get 'Base64' code
        b64_ON = get_b64(broadlink_ON)

        
        ### IR-Blaster (Tuya device) parameters
        ir_device = IRRemoteControlDevice(dev_id = 'eb...j', address = '192.168.x.y', local_key = 'H...ec', version = 3.5, control_type = 1, persist = False)

        ## Power OFF
        # by 'head/key' pair
        ir_device.send_key(head_OFF, key_OFF)
        
        # by 'Base64' code
        ir_device.send_button(b64_OFF)

      
        ## Power ON
        # by 'head/key' pair
        ir_device.send_key(head_ON, key_ON)
        
        # by 'Base64' code
        ir_device.send_button(b64_ON)

except KeyError:
    print('Error: invalid key')

except FileNotFoundError:
    print('Error: file was not found')
    
except json.JSONDecodeError:
    print('Error: Invalid JSON format')
