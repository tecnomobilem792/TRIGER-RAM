[app]
title = TRIGER RAM
package.name = trigerram
package.domain = org.trigerram
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.2.0
requirements = python3,kivy,pyjnius
orientation = portrait
fullscreen = 0

# Android permissions. Runtime permission prompts still need to be implemented
# before Bluetooth/Wi-Fi Direct can be used on a real device.
android.permissions = INTERNET,ACCESS_WIFI_STATE,CHANGE_WIFI_STATE,ACCESS_FINE_LOCATION,ACCESS_COARSE_LOCATION,BLUETOOTH,BLUETOOTH_ADMIN,BLUETOOTH_SCAN,BLUETOOTH_CONNECT,NEARBY_WIFI_DEVICES
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
