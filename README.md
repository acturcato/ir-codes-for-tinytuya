# ir-codes-for-tinytuya
A free and public repository of 'infrared codes' (head/key pair or Base64) for using with ['tinytuya'](https://github.com/jasonacox/tinytuya) library to manage climate systems, TVs, fans and lights using IR controllers (blasters).

Based on:
- [smartHomeHub/SmartIR](https://github.com/smartHomeHub/SmartIR)
- [crankyoldgit/IRremoteESP8266](https://github.com/crankyoldgit/IRremoteESP8266)
- [frawau/pyhvac](https://github.com/frawau/pyhvac)

<hr>

Script to send `head/key` pair to IR-Blaster using 'tinytuya' library:
```python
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

### 1 - Get from Iot Tuya Platform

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
8 - Convert the `key1` attribute to `key` **removing the first '0'** from stream. For example:
```python
key1 = "002%%0030B24D7B84E01F@^"
key = key1[1:]
key = "02%%0030B24D7B84E01F@^"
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


### 2 - Capture and Learning the IR signal of remote control

### 3 - Convert from public library 'pyhvac'
