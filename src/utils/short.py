import random
import string


class Link:
    def __init__(self, link: str) -> None:
        self.link = link

    def __validate_link(self) -> bool | str:
        if not (self.link.startswith("https://") or self.link.startswith("http://")):
            return False

        link_new = self.link.replace("https://", "").replace("http://", "")

        link_split = link_new.split("/")[0]
        domain = link_split.split(".")

        if len(link_split) <= 5 or len(domain) < 2:
            return False

        return link_new

    def __generate_random_string_id(self, length: int = 10) -> str:
        return "".join(random.choices(string.ascii_letters, k=length))

    def short_link_service(self) -> str | bool:
        link_val = self.__validate_link()

        if isinstance(link_val, bool):
            return False

        link_split = link_val.split("/")
        main_w_link = link_split[0]

        short_domain_len = (
            length if (length := len(main_w_link)) and length <= 5 else length // 2
        )

        link_id = self.__generate_random_string_id(short_domain_len)

        return f"short-{main_w_link[:5]}{link_id}"
