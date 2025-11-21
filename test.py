import pandas as pd
import re


df = pd.read_excel("imdb_top_1000.xls")

#female names set 
female_names = {
    "ayano", "akemi", "yoshiko", "sakshi", "fatima", "sanya", "nisa", "celile",
    "audrey", "annette", "thora", "bahare", "nafise", "frances", "ivana", "ariadna",
    "natalie", "rani", "chieko", "ingrid", "noémie", "adèle", "valeria", "kim",
    "brie", "aoi", "haru", "lisa", "viola", "charlize", "branka", "maggie", "saifei",
    "tatum", "harriet", "bette", "chloé", "keira", "nicole", "paige", "mayumi", "keiko",
    "linda", "norma", "anne", "julie", "susan", "celia", "gene", "dana", "emmanuelle",
    "kareena", "anamaria", "laura", "sibel", "naomi", "yoko", "juliette", "emi", "mia",
    "dianne", "jessica", "audrey", "monica", "ingrid", "felicity", "emma", "rachel",
    "sridevi", "takako", "rooney", "hye-ja", "noomi", "maggie", "nurgül", "brenda",
    "valerie", "gina", "léa", "adèle", "jennifer", "zooey", "angelina", "amy", "scarlett",
    "anna", "eileen", "dorothy", "dakota", "pamela", "madeleine", "rosanna", "jamie",
    "catherine", "alida", "audrey", "debra", "laia", "judi", "amy", "elena", "emma",
    "jodie", "patricia", "bae", "nicole", "fionnula", "alakina", "kate", "katharine",
    "jane","diane","caroline","sally","carrie","lorraine","renée","anne","anna","emma",
    "emily","sophia","grace","isabella","elizabeth","sarah","mia","olivia",
    "chloe","ava","ella","lucy","alice","maria","nina","kate","jennifer",
    "scarlett","natalie","angela","jessica","michelle","rachel","amy","sandra",
    "nicole","julia","meryl","keira","gal","margot","zoe","tessa"
}

# Function to detect female characters 
def has_female_character(row):
    stars = [row.get("Star1"), row.get("Star2"), row.get("Star3"), row.get("Star4")]
    for s in stars:
        if isinstance(s, str):
            # Split all parts of the name
            name_parts = re.split(r"[ \-']", s.lower())
            if any(part in female_names for part in name_parts):
                return True
    return False

#Functions for Mako Mori criteria 
def has_independent_arc(text):
    if not isinstance(text, str):
        return False
    
    arc_keywords = [
        "her own", "her journey", "a woman", "young woman", "she tries",
        "she seeks", "she dreams", "she fights", "a girl", "sister", "daughter",
        "woman who", "she struggles", "her story", "she must", "she works"
    ]
    
    return any(k in text.lower() for k in arc_keywords)

def dependent_on_men(text):
    if not isinstance(text, str):
        return True
    
    dependency_terms = ["wife", "girlfriend", "love interest", "mother of", "supports a man"]
    return any(t in text.lower() for t in dependency_terms)

# Apply Mako Mori test 
df["has_female"] = df.apply(has_female_character, axis=1)
df["female_arc"] = df["Overview"].apply(has_independent_arc)
df["dependent_on_man"] = df["Overview"].apply(dependent_on_men)

df["mako_mori_pass"] = df["has_female"] & df["female_arc"] & ~df["dependent_on_man"]

#Save results 
output_file = "imdb_top_1000_mako_mori.xlsx"
df.to_excel(output_file, index=False)

print(f"✅ File saved with Mako Mori results as '{output_file}'")
