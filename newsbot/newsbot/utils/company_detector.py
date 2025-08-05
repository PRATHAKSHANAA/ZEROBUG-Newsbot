# utils/company_detector.py
from thefuzz import process
import wikipedia

# Common big companies list (can expand later)
KNOWN_COMPANIES = [
    "Apple", "Samsung", "Toyota", "Tesla", "BYD", "Microsoft", "Google",
    "Amazon", "Meta", "Intel", "Nvidia", "Sony", "BMW", "Mercedes-Benz",
    "Hyundai", "Oppo", "Vivo", "Xiaomi", "Ford", "General Motors",
    "Tata Motors", "Mahindra", "Infosys", "Reliance Industries",
    "Huawei", "Lenovo", "Dell", "HP"
]

# Nicknames / product names mapped to companies
ALIAS_MAP = {
    "iphone": "Apple",
    "ipad": "Apple",
    "macbook": "Apple",
    "galaxy": "Samsung",
    "playstation": "Sony",
    "ps5": "Sony",
    "model s": "Tesla",
    "model 3": "Tesla",
    "nano": "Tata Motors"
}

def correct_company_name(name: str) -> str:
    """
    Correct typos and detect company names globally.
    """
    name_lower = name.lower().strip()

    # 1️⃣ Check alias mapping
    if name_lower in ALIAS_MAP:
        return ALIAS_MAP[name_lower]

    # 2️⃣ Fuzzy match against known companies
    best_match, score = process.extractOne(name, KNOWN_COMPANIES)
    if score > 75:
        return best_match

    # 3️⃣ Try Wikipedia for any global company
    try:
        search_results = wikipedia.search(name)
        if search_results:
            # Wikipedia returns exact entity name
            return search_results[0]
    except:
        pass

    # 4️⃣ Return original if nothing found
    return name

def extract_companies(user_input: str) -> list:
    """
    Detect and correct company names from user input (supports multi-company queries).
    """
    companies = []
    words = user_input.split()

    # Also check multi-word combinations for names like "Tata Motors"
    for i in range(len(words)):
        for j in range(i+1, len(words)+1):
            segment = " ".join(words[i:j])
            corrected = correct_company_name(segment)
            if corrected and corrected not in companies:
                companies.append(corrected)

    return companies
