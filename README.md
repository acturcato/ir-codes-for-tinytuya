# ir-codes-for-tinytuya
A free and public repository of 'infrared codes' (head/key pair or Base64) for using with ['tinytuya'](https://github.com/jasonacox/tinytuya) library to manage climate systems, TVs, fans and lights using IR controllers (blasters).

Based on:
- [smartHomeHub/SmartIR](https://github.com/smartHomeHub/SmartIR)
- [crankyoldgit/IRremoteESP8266](https://github.com/crankyoldgit/IRremoteESP8266)
- [frawau/pyhvac](https://github.com/frawau/pyhvac)

<hr>

Script to send `head/key` pair to IR-Blaster using 'tinytuya' library:
```python
# Based on: 'tinytuya' examples/Contrib/IRRemoteControlDevice-basic-sending-example.py

head = "020ed800000000000500150016003c00a700c0"
key = "02%%0030B24D7B84E01F@^"

# Send to IR-Blaster (using 'tinytuya' library)
from tinytuya.Contrib import IRRemoteControlDevice

# Set the IR device
ir_device = IRRemoteControlDevice(dev_id = 'eb...8j', address = '192.168.x.y', local_key = 'H...c', version = 3.5, control_type = 1, persist = False)

# Send command from 'head/key' pair
ir_device.send_key(head, key)
```
<hr>

**There are many ways to obtain `head/key` pairs. Choose yours.**

### 1º - Get from Tuya Platform
#### Difficulty: EASY (but laborious)
You can extract `head/key` pair using this procedure:

1 - Register a new IR device on Tuya Smart / Smart Life app (if not registered already) and map, setup or import your buttons.  
2 - Go to [Tuya Platform](https://platform.tuya.com/) and open your project under **Cloud > Project Management** section.  
3 - Go to the **Device** tab and select '**Debug Device**' on the parent device (for example 'IR-Blaster').  
4 - Go to **Device Logs** tab.  
5 - Now, from your app Tuya Smart / Smart Life, tap multiple times on the button you wish to control.  
6 - Browse/Refresh **Device Logs** section and retrieve the 'json data' like as:
```json
{
"control":"send_ir",
"head":"020ed800000000000500150016003c00a700c0",
"key1":"002%%0030B24D7B84E01F@^",
"type":0,
"delay":300
}
```
7 - Retrieve `head` and `key1` attribute that matches your tapping timestamp from step 5 above
(the `key1` attribute is a base64 string that contains the IR signal).  
8 - Convert the `key1` attribute to `key` **removing the leading '0'** from stream. For example: 
```python
key1 = "002%%0030B24D7B84E01F@^"
key = key1[1:]
# Output
# key: "02%%0030B24D7B84E01F@^"
```
9 - At finish, you got the `head/key` pair:
```python
head = "020ed800000000000500150016003c00a700c0"
key = "02%%0030B24D7B84E01F@^"
```
Attention! You need to **repeat these steps for each button** (cloud logging is not always sequential).

**TIP!**  
You can send directly the `key1` code using 'tinytuya' library
```python
import tinytuya
from tinytuya.Contrib import IRRemoteControlDevice

key1 = "002%%0030B24D7B84E01F@^"

ir_device = IRRemoteControlDevice(dev_id = 'eb...8j', address = '192.168.x.y', local_key = 'H...c', version = 3.5, control_type = 1, persist = False)

# The IR Commands JSON has the following format:
command = {
    "control": "send_ir",
    "head": "",
    "key1": key1,
    "type": 0,
    "delay": 300,
}

# Sending the IR command:
payload = ir_device.generate_payload(tinytuya.CONTROL, {"201": json.dumps(command)})
ir_device.send(payload)
```
Capturing `key1` from the Tuya Platform device logs is a **reliable way** to obtain them without repeated learn-mode sessions.

More details in: https://github.com/jasonacox/tinytuya#version-33---universal-ir-controller-with-optional-temphumidity

<br>

### 2º - Capture and learning the IR signal directly from remote control unit
#### Difficulty: MEDIUM (because you need the remote control unit)
You can use the script below:
```python
# Based on: 'tinytuya' examples/Contrib/IRRemoteControlDevice-basic-learning-example.py

import sys
import tinytuya
from tinytuya.Contrib import IRRemoteControlDevice
from time import sleep

# Create the device.
ir = IRRemoteControlDevice( 'eb...8j', '192.168.x.y', 'H...c', version=3.5, control_type = 1, persist=True )

# Learn a new remote
print("Press button on your remote control")
b64 = ir.receive_button(timeout=15)
if (b64 == None):
    print("Timeout, button code is not received")
    sys.exit(1)

print("Received button:", b64)

# Convert to pulses
pulses = ir.base64_to_pulses(b64)
print( IRRemoteControlDevice.print_pulses( pulses ) )

# See if we can decode it into 'head/key' pair
headkey = IRRemoteControlDevice.pulses_to_head_key( pulses )
if headkey:
    head, key = headkey
    print( 'Parsed button into head/key:' )
    print( 'head:', head )
    print( 'key:', key )

else:
    print( 'Could not parse button into head/key pair, keeping as base64.' )
```
More details in: https://github.com/jasonacox/tinytuya/blob/master/examples/Contrib/IRRemoteControlDevice-basic-learning-example.py

<br>

### 3º - Convert from database of 'pyhvac' library
#### Difficulty: VERY EASY (but working only AC units)
Using the '[pyhvac2tinytuya](https://github.com/acturcato/pyhvac2tinytuya)' library.

You can use the script below:
```python
# Based on: 'pyhvac2tinytuya' /pyhvac2tinytuya/test_initial.py

from pyhvac2tinytuya import convert2headkey

# Example 1 - Convert to 'head/key' pair for Midea - OFF
head, key = convert2headkey('Midea', 'COOLIX protocol', False, 'cool', 23, 'auto')
print(head)
# Output:
# 010ED80000000000040015003F00AD00C7
print(key)
# Output:
# 01$$0030B24D7B84E01F@%$$0030B24D7B84E01F@$

# Example 2 - Convert to 'head/key' pair for Daikin - ON, COOL, 21ºC, fan auto
head, key = convert2headkey('Daikin', 'DAIKIN216 protocol', True, 'cool', 21, 'auto')
print(head)
# Output:
# 010ed800000000000700100032004100860536002603c9
print(key)
# Output:
# 01000500@*%$0040885BE400A30000EB@^%$0040885BE4004200002A@^%$0098885BE400009C5400050000600600008301003D@&
```
More details in: [acturcato/pyhvac2tinytuya](https://github.com/acturcato/pyhvac2tinytuya)

<br>

### 4º - Convert from Broadlink database of 'SmartIR' library
#### Difficulty: EASY (and working for climate devices, media players, fans and lights 🤩)

Using the combo libraries:
- [SmartIR](https://github.com/smartHomeHub/SmartIR)
- [pyhvac](https://github.com/frawau/pyhvac)
- [tinytuya](https://github.com/jasonacox/tinytuya)

You can use the scripts below:
#### Simple example
```python
# Based on: 'ir-codes-for-tinytuya' examples/convert_Base64_to_HeadKey.py

import base64
from pyhvac.ir import formats
from tinytuya.Contrib import IRRemoteControlDevice

### BROADLINK packet from 'SmartIR' library (climate/1388.json)
### Model: Midea 42MAQA09S5

# Example 1 - Command OFF
broadlink = 'JgDKAI2REjQSEhE1EjUSERIREjUREhIREjUREhIREjUQNhATETYPFBI1EDYQNxE1EhEQNxI0EjUSERATERMREhA2EhIQExE1EjUSNRATEBMQExMQEhIQExESERIRNhI1ETUSNRE1EqqRjxI1EhEQNxE1EhEQFBI0EhIPFA83ExEQExA2EjUTEBA3EBMQNhM0EDYSNRIREjURNRI1ERIQExATERMQNhMQERMQNhI1EjQREw8UEBMQExETERIQExATETYQNhI1EDYTNBIADQU='

broadlink_bytes = broadlink.encode()
broadlink_ok = base64.b64decode(broadlink_bytes)
#print(broadlink_ok) #debug

pulses = formats.from_broadlink(broadlink_ok)
#print(pulses) #debug

# convert 'Pulses' into 'head/key' format
headkey = IRRemoteControlDevice.pulses_to_head_key( pulses, freq=38 )
if headkey:
    head, key = headkey

print(head)
# Output:
# 010ED80000000000070014003E00A50012001700C50F11
print(key)
# Output:
# 01$$000DB248%#%^@#%^@#%#%#@#@@%#@#@#@@%^@^@@%#@@%^@#@#@#%^%^%^^%@@%^00073E@&$$@#@@%#@#@@%^@#@@%^%#^@%^%#@#^%%#%^%#^#%#0006B8%^%^@^%#^%@^%#@#@#@^%^%^%^@^@@%^%^@#%#@#%#^#@*


# Example 2 - Command ON COOL 21ºC FAN AUTO
broadlink = 'JgDKAI6QETURExA2ETYSERESEzQREhESETYTEBESETYRNhATEzMRNhESETYQNhI1ETURNhE1ERMSNBESERMPFBESERMQExESETYQNhMQExEQExMQERISNRMQERMQNhE2EDYRNhI0E6qOkhI0ERMSNBE2EhETEBE2EBMTEBM0EhEREhM0EzMRExA2EzQSERE2EDYTNBI0EzQSNBETEDYTEBETEhEQExESExESERA3EDYQExMREBMQExMQETYTEBMQETYQNhM0EzQQNhMADQU='

broadlink_bytes = broadlink.encode()
broadlink_ok = base64.b64decode(broadlink_bytes)
#print(broadlink_ok) #debug

pulses = formats.from_broadlink(broadlink_ok)
#print(pulses) #debug

# convert 'Pulses' into 'head/key' format
headkey = IRRemoteControlDevice.pulses_to_head_key( pulses, freq=38 )
if headkey:
    head, key = headkey

print(head)
# Output:
# 020ED800000000000600120016003D00A700C50F11
print(key)
# Output:
# 01%%0004B0#@@##$@#@#@$#@000460#$0004B0#$0004E0#$00090180#@#@@##@@##$#@000578#$#^%%#$@##$@$#@#@@$@##@#$#@@##$#$@#@$#$#@@$@$#$#$#$#$@#@$#@@##@@#@##@#@@$@$@##@@#@##@@$#@#@@$@$#$#$@$#&
```

#### Complete example
See: [examples/send_command_from_SmartIR.py](https://github.com/acturcato/ir-codes-for-tinytuya/blob/main/examples/send_command_from_SmartIR.py)
```python
import base64, json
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
```
