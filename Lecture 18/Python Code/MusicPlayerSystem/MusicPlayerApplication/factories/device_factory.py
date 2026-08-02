from device.bluetooth_speaker_adapter import BluetoothSpeakerAdapter
from device.headphones_adapter import HeadphonesAdapter
from device.i_audio_output_device import IAudioOutputDevice
from device.wired_speaker_adapter import WiredSpeakerAdapter
from enums.device_type import DeviceType
from external.bluetooth_speaker_api import BluetoothSpeakerAPI
from external.headphones_api import HeadphonesAPI
from external.wired_speaker_api import WiredSpeakerAPI


class DeviceFactory:
    @staticmethod
    def create_device(device_type: DeviceType) -> IAudioOutputDevice:
        match device_type:
            case DeviceType.BLUETOOTH:
                return BluetoothSpeakerAdapter(BluetoothSpeakerAPI())
            case DeviceType.WIRED:
                return WiredSpeakerAdapter(WiredSpeakerAPI())
            case DeviceType.HEADPHONES:
                return HeadphonesAdapter(HeadphonesAPI())
            case _ as unreachable:
                raise AssertionError(f"Unhandled device type: {unreachable!r}")
