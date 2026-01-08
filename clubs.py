from pyscript import document, when

clubs = {
    "math": {
        "name": "Math Club",
        "description": "Solve challenging problems, join math contests, and sharpen analytical skills.",
        "meeting": "Every Monday 3:30–5:00 PM",
        "location": "Room 201",
        "advisor": "Mr. Garcia",
        "members": 20,
        "category": "Academic",
    },
    "science": {
        "name": "Science Club",
        "description": "Conduct experiments, join science fairs, and explore scientific discoveries.",
        "meeting": "Every Tuesday 3:30–5:00 PM",
        "location": "Science Laboratory",
        "advisor": "Ms. Trinidad",
        "members": 24,
        "category": "Academic",
    },
    "socialstudies": {
        "name": "Social Studies Club",
        "description": "Discuss history, culture, and current events through interactive activities.",
        "meeting": "Every Wednesday 3:30–5:00 PM",
        "location": "Room 203",
        "advisor": "Mr. Mercado",
        "members": 21,
        "category": "Academic",
    },
    "comarts": {
        "name": "ComArts Club",
        "description": "Create digital media, photography, and school publication content.",
        "meeting": "Every Thursday 3:30–5:00 PM",
        "location": "Media Room",
        "advisor": "Mr. Alegrid",
        "members": 18,
        "category": "Creative",
    },
    "basketball": {
        "name": "Varsity Basketball",
        "description": "Train for interschool tournaments and develop teamwork and discipline.",
        "meeting": "Every Friday 4:00–6:00 PM",
        "location": "Covered Court",
        "advisor": "Mr. Layug",
        "members": 15,
        "category": "Athletic",
    },
    "volleyball": {
        "name": "Varsity Volleyball",
        "description": "Train for interschool tournaments and develop teamwork and discipline.",
        "meeting": "Every Saturday 8:00–10:00 AM",
        "location": "Covered Court",
        "advisor": "Mr. Layug",
        "members": 16,
        "category": "Athletic",
    }
}

select = document.querySelector("#clubSelect")
out = document.querySelector("#clubInfo")

def render():
    key = select.value
    c = clubs.get(key, {})
    out.innerText = (
        f"{c.get('name','')}\n"
        f"Description: {c.get('description','')}\n"
        f"Meeting Time: {c.get('meeting','')}\n"
        f"Location: {c.get('location','')}\n"
        f"Advisor: {c.get('advisor','')}\n"
        f"Number of Members: {c.get('members','')}\n"
        f"Category: {c.get('category','')}"
    )

@when("input", "#clubSelect")
def _(_event=None):
    render()

render()
