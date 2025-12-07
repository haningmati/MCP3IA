from mcp.server.fastmcp import FastMCP
import os
import json

# Chemin absolu vers le dossier resources
FLIGHTS_PATH = r"C:\\Users\\MSI\\Downloads\\MCP3IA42\\MCP3IA4\\.vscode\\flights.json"


# Création du serveur
mcp = FastMCP(name="Aéroport Info")


def _load_flights():
    with open(FLIGHTS_PATH, "r", encoding="utf-8") as f:
        return json.load(f).get("flights", [])


# ──────────────────────────────────────────────────────────────
# EXPOSITION D'UNE RESOURCE (fichier JSON lisible par l'LLM)
# ──────────────────────────────────────────────────────────────
@mcp.resource("flights://today")
def flights_resource():
    """
    Resource qui expose la liste des vols du jour.
    L'URL 'flights://today' sera visible par Copilot/Claude.
    """
    with open(FLIGHTS_PATH, "r", encoding="utf-8") as f:
        return f.read()


@mcp.tool()
def find_flight(flight_number: str) -> str:
    """Trouve un vol par son numéro (ex: AF1234)"""
    flights = _load_flights()
    for flight in flights:
        if flight.get("flight_number", "").upper() == flight_number.upper():
            return f"""✈️
Vol {flight["flight_number"]} ({flight["airline"]})
{flight["departure_city"]} → {flight["arrival_city"]}
Départ : {flight["departure_time"]} | Arrivée : {flight["arrival_time"]}
Statut : {flight["status"]}
"""
    return f"Vol {flight_number} non trouvé aujourd'hui."


@mcp.tool()
def flights_to(destination: str) -> str:
    """Liste tous les vols à destination d'une ville aujourd'hui."""
    flights = _load_flights()
    matches = [f for f in flights if destination.lower() in f["arrival_city"].lower()]

    if not matches:
        return f"Aucun vol trouvé vers {destination.title()} aujourd'hui."

    result = f"Vols vers {destination.title()} ({len(matches)} trouvé(s)) :\n\n"
    for f in matches:
        result += (
            f"• {f['flight_number']} ({f['airline']}) → "
            f"{f['arrival_city']} à {f['arrival_time']} – {f['status']}\n"
        )

    return result.strip()
import json

# Supposons que tu as ton JSON dans un fichier flights.json
with open("flights.json", "r", encoding="utf-8") as file:
    data = json.load(file)

flights = data["flights"]

# Fonction pour filtrer par statut
def filter_by_status(flights, status):
    return [f for f in flights if f["status"] == status]

# Exemple : vols retardés
retardes = filter_by_status(flights, "Retardé")
print("Vols retardés :")
for f in retardes:
    print(f"{f['flight_number']} - {f['airline']} de {f['departure_city']} à {f['arrival_city']}")

# Exemple : vols partant de Paris avant 17h
def flights_from_paris_before_time(flights, time_limit):
    return [f for f in flights if f["departure_city"] == "Paris" and f["departure_time"] < time_limit]

urgent_flights = flights_from_paris_before_time(flights, "17:00")
print("\nVols de Paris avant 17h :")
for f in urgent_flights:
    print(f"{f['flight_number']} - {f['airline']} à {f['departure_time']}")


# Lancement
if __name__ == "__main__":
    mcp.run(transport="stdio")  # pour VS Code Copilot
