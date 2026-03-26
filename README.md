# ScreenCapture
Captures a screenshot of the MOQP Route Planning Map, then
crops the map to remove the instruction box. The resulting
screenshot gets saved as a .png file.   Also includes a 
script to upload the resulting  screenshot to W0MA.ORG
for use on the MOQP home page.

NOTE: This will need to be updated yearly to capture the 
correct web page screen.

## Requirements
1. Linux host (Raspberry Pi or cloud based VM will work).
2. Python3.
3. Pip3.
4. The selenium python package for fetching the web page screenshot.
5. The pillow python package to crop the fetched screenshot.

The python specific requirements may be found  in the file misc/requirements.txt.

## Installation
1. Setup the Linux host and make sure it's up to date. On a Raspberry Pi, get
   the latest image and install it, then perform updates (sudo apt update; 
   sudo apt upgrade). 
2. Install the files for this repository in a folder of your choosing.
2. Setup python as a virtual environment in the same folder you put the 
   repo files in: python -m venv .venv
4. Activate your virtual python: ./venv/bin/activate
5. Install the python required modules: pip install -r misc/requirements.txt

## Usage
1. To run, execute the shell script makescreenshot.sh.
2. NOTE: This was implimented as a quick and dirty utility for 2026. It should
   be enhanced to allow the URL to screenshot and the output file name to be
   passed as parameters.
