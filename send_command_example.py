from tinytuya.Contrib import IRRemoteControlDevice
import json

# IR-Blaster (Tuya device) parameters
DEVICE_ID = '(edit here)'
LOCAL_KEY = '(edit here)'
IP_ADDRESS = '(edit here)'

try:
    with open('./codes/climate/admiral_001.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
        
        #print('data: ' + str(data))
        
        #OFF
        head, key = data['commands']['off']
        
        #ON COOL AUTO 21ºC
        #head, key = data['commands']['cool']['auto']['21']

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
