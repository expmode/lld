from device.i_audio_output_device import IAudioOutputDevice
from enums.device_type import DeviceType
from factories.device_factory import DeviceFactory


class DeviceManager:
    _instance = None

    def __init__(self):
        self.current_output_device: IAudioOutputDevice | None = None

    @classmethod
    def get_instance(cls) -> "DeviceManager":
        if cls._instance is None:
            cls._instance = DeviceManager()
        return cls._instance

    def connect(self, device_type: DeviceType) -> None:
        self.current_output_device = DeviceFactory.create_device(device_type)

        match device_type:
            case DeviceType.BLUETOOTH:
                print("Bluetooth device connected ")
            case DeviceType.WIRED:
                print("Wired device connected ")
            case DeviceType.HEADPHONES:
                print("Headphones connected ")
            case _ as unreachable:
                raise AssertionError(f"Unhandled device type: {unreachable!r}")

    def get_output_device(self) -> IAudioOutputDevice:
        if self.current_output_device is None:
            raise RuntimeError("No output device is connected.")
        return self.current_output_device

    def has_output_device(self) -> bool:
        return self.current_output_device is not None
