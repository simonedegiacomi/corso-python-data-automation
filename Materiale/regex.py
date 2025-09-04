import re

log_pattern = re.compile(
    r"^(?P<host>\S+) "           # host (IP/dominio)
    r"\S+ \S+ "                  # caratteri da ignorare 
    r"\[(?P<datetime>[^\]]+)\] " # data e ora
    r'"(?P<request>[^"]+)" '     # URL della richiesta
    r"(?P<status>\d{3}) "        # Stato risposta
    r"(?P<bytes>\d+|-)$"         # Dimensione della risposta
)
