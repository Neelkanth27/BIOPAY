@echo off
arduino-cli.exe compile --fqbn arduino:avr:uno %1
arduino-cli.exe upload -p COM5 --fqbn arduino:avr:uno %1