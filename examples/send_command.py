# More Details: https://github.com/jasonacox/tinytuya/blob/master/examples/Contrib/IRRemoteControlDevice-basic-sending-example.py

from tinytuya.Contrib import IRRemoteControlDevice
import json

# IR-Blaster (Tuya device) parameters
DEVICE_ID = 'DEVICE_ID_HERE'
LOCAL_KEY = 'LOCAL_KEY_HERE'
IP_ADDRESS = 'IP_ADDRESS_HERE'

try:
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

        ir_device = IRRemoteControlDevice(dev_id = DEVICE_ID, address = IP_ADDRESS, local_key = LOCAL_KEY, version = 3.5, control_type = 1, persist = False)
        ir_device.send_key(head, key)

except KeyError:
    print('Error: invalid key')

except FileNotFoundError:
    print('Error: file was not found')
    
except json.JSONDecodeError:
    print('Error: Invalid JSON format')
