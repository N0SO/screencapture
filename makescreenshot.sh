#!/bin/bash
SC_PATH=/home/pi/Projects/screencapture
cd $SC_PATH

# Enable python env and run screeshot
source .venv/bin/activate
./screenshot.py # Grab a screenshot

#update screenshot image on w0ma.org
scp screenshot.png w0ma@w0ma.org:~/html/images/MOQP2026/
