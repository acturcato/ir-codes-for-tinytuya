# ir-codes-for-tinytuya
A free and public repository of 'infrared codes' (head/key pair or Base64) for using with ['tinytuya' library](https://github.com/jasonacox/tinytuya) to manage climate systems, TVs, fans and lights using IR controllers (blasters).

Based on:
- [smartHomeHub/SmartIR](https://github.com/smartHomeHub/SmartIR)
- [crankyoldgit/IRremoteESP8266](https://github.com/crankyoldgit/IRremoteESP8266)
- [frawau/pyhvac](https://github.com/frawau/pyhvac)

<hr>  

There are basically **three ways** to obtain the `head/key` pairs:

### 1 - Get from Iot Tuya Platform

#### Level: EASY but laborious
The `key1` attribute is a base64 string that contains the IR signal.

You can extract `head/key` pair using this procedure:

1 - Register a new IR device on Tuya Smart / Smart Life app (if not registered already) and map, setup or import your buttons.  
2 - Go to [Tuya Platform](https://platform.tuya.com/) and open your project under **Cloud > Project Management** section.  
3 - Go to the **Device** tab and select '**Debug Device**' on the parent device (for example 'IR-Blaster').  
4 - Go to **Device Logs** tab.  
5 - Now, from your app Tuya Smart / Smart Life, tap multiple times on the button you wish to control.  
6 - Browse/Refresh **Device Logs** section and retrieve the 'json data' like as:
```json
{"control":"send_ir",
"head":"020ed900000000000c001400120013003b0016007100530167015c07d0003f0018",
"key1":"001&@@@%#0007DA%$000240%#000240%#%$%#%$%$@^001BECDB64C0^#^@0002C0%#%$%#%$*&)$%#000280^@0005B0%$000280%$%#%$%#000180%$%#%$%#%@%$%#%$000BB6C0%$000280%$%#0002C0%@%#0007CC%$%#%$%#Q",
"type":0,
"delay":300}
```
7 - Retrieve `head` and `key1` attribute that matches your tapping timestamp from step 5 above.  
8 - Convert the `key1` attribute to `key` **removing the first '0'** from stream. For example:
```python
key1 = "001&@@@%#0007DA%$000240%#000240%#%$%#%$%$@^001BECDB64C0^#^@0002C0%#%$%#%$*&)$%#000280^@0005B0%$000280%$%#%$%#000180%$%#%$%#%@%$%#%$000BB6C0%$000280%$%#0002C0%@%#0007CC%$%#%$%#Q"
key = key1[1:]
key = "01&@@@%#0007DA%$000240%#000240%#%$%#%$%$@^001BECDB64C0^#^@0002C0%#%$%#%$*&)$%#000280^@0005B0%$000280%$%#%$%#000180%$%#%$%#%@%$%#%$000BB6C0%$000280%$%#0002C0%@%#0007CC%$%#%$%#Q"
```
9 - At finish, you got the `head/key` pair:
```python
head = "020ed900000000000c001400120013003b0016007100530167015c07d0003f0018"
key = "01&@@@%#0007DA%$000240%#000240%#%$%#%$%$@^001BECDB64C0^#^@0002C0%#%$%#%$*&)$%#000280^@0005B0%$000280%$%#%$%#000180%$%#%$%#%@%$%#%$000BB6C0%$000280%$%#0002C0%@%#0007CC%$%#%$%#Q"
```

Attention! You need to **repeat these steps for each button** (cloud logging is not always sequential).

### 2 - Capture and Learning the IR signal of remote control

### 3 - Convert from public library 'pyhvac'
