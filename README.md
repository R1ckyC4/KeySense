# KeySense
Wi-Fi Sensing and Secret Keys from the Same Channel

This simulation will model the wireless channel between two Wifi Radios (Esp32s hopefully). Using the channel data, the radios would be able to detect human motion through changes in the channel state infomation (CSI). Additionally, using flucuations in the channel, these two radios can generate a shared secret key for encryption through a process called physical-layer key generation (PLKG). I will attach a research paper on how PLKG works later.

PLKG works by having the wireless channel between two radios, Alice and Bob, be identical for both (reciprocity), and not for an eavesdropper Eve.