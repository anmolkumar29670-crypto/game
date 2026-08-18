[app]

# (str) Title of your application
title = Anmol Game

# (str) Package name (must be lowercase, no spaces)
package.name = anmolgame

# (str) Package domain (needed for android packaging)
package.domain = org.anmol

# (str) Source code where the main.py lives
source.dir = .

# (list) Source files to include
source.include_exts = py,png,jpg,jpeg,mp3,ogg,wav,ttf,otf

# (str) Application versioning
version = 0.1

# (list) Application requirements
requirements = python3,pygame

# (str) Supported orientations (landscape, portrait, or all)
orientation = landscape

# (bool) Fullscreen mode
fullscreen = 1

# (list) Permissions
android.permissions = INTERNET

# (int) Target Android API
android.api = 33

# (int) Minimum API supported
android.minapi = 21

# (str) Android NDK architecture (arm64-v8a target for fast & stable build)
android.archs = arm64-v8a

# (bool) Enable AndroidX support
android.androidx = True

[buildozer]

# (int) Log level (2 = detailed debug output)
log_level = 2

# (int) Display warning if buildozer is run as root
warn_on_root = 1
