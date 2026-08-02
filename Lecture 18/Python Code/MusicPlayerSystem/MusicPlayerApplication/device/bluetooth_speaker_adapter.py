from device.i_audio_output_device import IAudioOutputDevice
from external.bluetooth_speaker_api import BluetoothSpeakerAPI
from models.song import Song


class BluetoothSpeakerAdapter(IAudioOutputDevice):
    def __init__(self, bluetooth_api: BluetoothSpeakerAPI):
        self.bluetooth_api = bluetooth_api

    def play_audio(self, song: Song) -> None:
        payload = f"{song.title} by {song.artist}"
        self.bluetooth_api.play_sound_via_bluetooth(payload)
