[app]

title = LCMG Répertoire téléphonique
package.name = lcmgrepertoire
package.domain = org.lcmg

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0
requirements = python3,kivy==2.3.1,pyjnius,android,sqlite3

orientation = all
fullscreen = 0

icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/icon.png

android.api = 33
android.minapi = 24
android.ndk = 28c
android.build_tools = 34.0.0
android.accept_sdk_license = True
p4a.branch = develop
android.archs = arm64-v8a,x86_64

[buildozer]

log_level = 2
warn_on_root = 1


