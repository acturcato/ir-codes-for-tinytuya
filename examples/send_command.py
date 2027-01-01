# ir-codes-for-tinytuya 'Send Command' Example
# -*- coding: utf-8 -*-
"""
 Example key-sending script using the community-contributed Python module for Tuya WiFi smart universal remote control simulators and database from 'ir-codes-for-tinytuya' library.

 Author: acturcato (https://github.com/acturcato)
 Date: 2027-01-01
 
 For more information see:
 https://github.com/jasonacox/tinytuya/blob/master/examples/Contrib/IRRemoteControlDevice-basic-sending-example.py
 https://github.com/acturcato/ir-codes-for-tinytuya

"""
from tinytuya.Contrib import IRRemoteControlDevice
import json

try:
    # from 'ir-codes-for-tinytuya' library (codes/climate/admiral_001.json). Change for your model!
    with open('./codes/climate/admiral_001.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
        #print('data: ' + str(data))
        
        # HEAD
        head = data['head']
        
        # KEY - OFF
        key = data['commands']['off']
        
        # KEY - ON COOL AUTO 21ºC
        #key = data['commands']['cool']['auto']['21']

        print('head: ' + head)
        print('key: ' + key)

        # IR-Blaster (Tuya device) parameters
        ir_device = IRRemoteControlDevice(dev_id = 'eb...j', address = '192.168.x.y', local_key = 'H...ec', version = 3.5, control_type = 1, persist = False)
        ir_device.send_key(head, key)

except KeyError:
    print('Error: invalid key')

except FileNotFoundError:
    print('Error: file was not found')
    
except json.JSONDecodeError:
    print('Error: Invalid JSON format')
