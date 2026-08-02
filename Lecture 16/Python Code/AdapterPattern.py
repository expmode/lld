from abc import ABC, abstractmethod


class IReports(ABC):
    @abstractmethod
    def get_json_data(self, data: str) -> str:
        pass


class XmlDataProvider:
    def get_xml_data(self, data: str) -> str:
        sep = data.index(":")
        name = data[:sep]
        id_value = data[sep + 1 :]
        return f"<user><name>{name}</name><id>{id_value}</id></user>"


class XmlDataProviderAdapter(IReports):
    def __init__(self, provider: XmlDataProvider):
        self.xml_provider = provider

    def get_json_data(self, data: str) -> str:
        xml = self.xml_provider.get_xml_data(data)

        start_name = xml.index("<name>") + 6
        end_name = xml.index("</name>")
        name = xml[start_name:end_name]

        start_id = xml.index("<id>") + 4
        end_id = xml.index("</id>")
        id_value = xml[start_id:end_id]

        return f'{{"name":"{name}", "id":{id_value}}}'


class Client:
    def get_report(self, report: IReports, raw_data: str) -> None:
        print("Processed JSON: " + report.get_json_data(raw_data))


def main() -> None:
    xml_prov = XmlDataProvider()
    adapter = XmlDataProviderAdapter(xml_prov)
    raw_data = "Alice:42"
    client = Client()
    client.get_report(adapter, raw_data)


if __name__ == "__main__":
    main()
