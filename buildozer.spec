
[app]

title = VIBE PLAYER
package.name = vibeplayer
package.domain = com.vibe.music

source.dir = .
source.include_exts = py
version = 1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.permissions = READ_EXTERNAL_STORAGE,READ_MEDIA_AUDIO,POST_NOTIFICATIONS
android.accept_sdk_license = True
android.api = 35
android.minapi = 23
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

[buildozer]

log_level = 2
warn_on_root = 1

