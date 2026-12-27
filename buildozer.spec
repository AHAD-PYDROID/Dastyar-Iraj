
[app]

title = Dastyar Iraj
package.name = dastyariraj
package.domain = org.ahadpydroid

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,ttf,otf,mp3,wav,json

version = 1.0

requirements = python3,kivy,arabic-reshaper,python-bidi
p4a.branch = v2024.01.21

orientation = portrait
fullscreen = 0

android.api = 35
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
android.sdk_path = /usr/local/lib/android/sdk

[buildozer]

log_level = 2
warn_on_root = 1
