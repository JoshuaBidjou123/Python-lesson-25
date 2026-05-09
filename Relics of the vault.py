# TASK 1 generate_chamber
def generate_chamber(idx: int, history: list) -> dict:
    name = CHAMBER_NAMES[idx % len(CHAMBER_NAMES)]
    hist = " | ".join(history[ -3:]) if history else "None"
    text = call groq(
        "Write immersive fantasy-mystery chamber descriptions. Output JSON: title, description , clue.", 
         f"Chmaber {idx+1}. Title: (name). History: (hist). Return valid JSON only.",
         1.0
    )
    if text:
        try:
            d = json.loads(text)
        if all(k in d for k in ["title", "description", "clue"]): return d except Exception: pass
clues = ["A cracked clock face points toward a hidden seam in the wall.",
         "A blue cryatal hums whenever the truth is spoken nearby.",
         " Dust shifts in a pattern that looks almost like writing.",
         "A silent spark jumps between metal rings above the doorway."]
return {"title": name,
        "description": f"{name} opens before you like a forgotten dream. Pale light spills across ancient stone.",
        "clue": clues [idx % len(clues)]}

# TASK 2 - genreate_relic
def generate_relic(chamber_title: str, description: str, count: int) -> dict:
    text = call_groq(
        "Create magical relics for a vault adventure. Output JSON: name, rarity, lore, power, art_prompt. Rarity: Common/Rare/Epic/Legendary.",
        f"Relic from: {chamber_title}\n{description}\nRelics so far: {count}\nReturn valid JSON only.", 1.0)
    if text:
        try:
            d = json.loads(text)
            if all(k in d for k in["name", "rarity", "lore", "power", "art_prompt"]):
                return d
        except Exception: pass
        d = RELIC_FALLBACKS[count % len(RELIC_FALLBACKS)].copy()
        d["lore"] += f"It resonates with the memory of {chamber_history}."
        return d
    
# TASK 3