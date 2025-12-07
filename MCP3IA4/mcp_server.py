import os
import django
from fastmcp import FastMCP
from asgiref.sync import sync_to_async

# Initialiser Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "firstProject.settings")
django.setup()

# Import des modèles
from ConferenceApp.models import Conference
from SessionApp.models import Session

# Créer un serveur MCP
mcp = FastMCP("Conference Assistant")

# -------------------------
# Tool a: Lister toutes les conférences
# -------------------------
@mcp.tool()
async def list_conferences() -> str:
    @sync_to_async
    def _get_conferences():
        return list(Conference.objects.all())
    
    conferences = await _get_conferences()
    if not conferences:
        return "No conferences found."
    
    return "\n".join([f"- {c.name} ({c.start_date} to {c.end_date})" for c in conferences])

# -------------------------
# Tool b: Détails d'une conférence
# -------------------------
@mcp.tool()
async def get_conference_details(name: str) -> str:
    @sync_to_async
    def _get_conference():
        try:
            return Conference.objects.get(name__icontains=name)
        except Conference.DoesNotExist:
            return None
        except Conference.MultipleObjectsReturned:
            return "MULTIPLE"
    
    conference = await _get_conference()
    if conference == "MULTIPLE":
        return f"Multiple conferences found matching '{name}'. Please be more specific."
    if not conference:
        return f"Conference '{name}' not found."
    
    return (
        f"Name: {conference.name}\n"
        f"Theme: {conference.get_theme_display()}\n"
        f"Location: {conference.location}\n"
        f"Dates: {conference.start_date} to {conference.end_date}\n"
        f"Description: {conference.description}"
    )

# -------------------------
# Tool c: Lister les sessions d'une conférence
# -------------------------
@mcp.tool()
async def list_sessions(conference_name: str) -> str:
    @sync_to_async
    def _get_sessions():
        try:
            conference = Conference.objects.get(name__icontains=conference_name)
            return list(conference.sessions.all()), conference
        except Conference.DoesNotExist:
            return None, None
        except Conference.MultipleObjectsReturned:
            return "MULTIPLE", None

    result, conference = await _get_sessions()
    if result == "MULTIPLE":
        return f"Multiple conferences found matching '{conference_name}'. Please be more specific."
    if conference is None:
        return f"Conference '{conference_name}' not found."

    sessions = result
    if not sessions:
        return f"No sessions found for conference '{conference.name}'."

    return "\n".join([f"- {s.title} ({s.start_time} - {s.end_time}) in {s.room}\n  Topic: {s.topic}" for s in sessions])

# -------------------------
# Tool d: Tool libre (ex: filtrer par thème)
# -------------------------
@mcp.tool()
async def filter_conferences_by_theme(theme: str) -> str:
    @sync_to_async
    def _filter():
        return list(Conference.objects.filter(theme__icontains=theme))
    
    conferences = await _filter()
    if not conferences:
        return f"No conferences found with theme '{theme}'."
    
    return "\n".join([f"- {c.name} ({c.start_date} to {c.end_date})" for c in conferences])

# -------------------------
# Lancer le serveur
# -------------------------
if __name__ == "__main__":
    mcp.run(transport="stdio")
