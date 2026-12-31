# ir-codes-for-tinytuya
A free and public repository of 'infrared codes' (head/key pair or Base64) for using with ['tinytuya'](https://github.com/jasonacox/tinytuya) library to manage climate systems, TVs, fans and lights using IR controllers (blasters).

Based on:
- [smartHomeHub/SmartIR](https://github.com/smartHomeHub/SmartIR)
- [crankyoldgit/IRremoteESP8266](https://github.com/crankyoldgit/IRremoteESP8266)
- [frawau/pyhvac](https://github.com/frawau/pyhvac)

<hr>

Script to send `head/key` pair to IR-Blaster using 'tinytuya' library:
```python
# Based on: examples/Contrib/IRRemoteControlDevice-basic-sending-example.py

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

There are basically **three ways** to obtain the `head/key` pairs:

### 1º - Get from Tuya Platform
#### Level: EASY (but laborious)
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
More details in: https://github.com/jasonacox/tinytuya#version-33---universal-ir-controller-with-optional-temphumidity

<br>

### 2º - Capture and learning the IR signal directly from remote control unit
#### Level: MEDIUM (because you need the remote control unit)
You can use the script below:
```python
# Based on: examples/Contrib/IRRemoteControlDevice-basic-learning-example.py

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
#### Level: VERY EASY (but working only AC units)
Using the '[pyhvac2tinytuya](https://github.com/acturcato/pyhvac2tinytuya)' library.

You can use the script below:
```python
# Based on: https://github.com/acturcato/pyhvac2tinytuya/blob/main/pyhvac2tinytuya/test_initial.py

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
