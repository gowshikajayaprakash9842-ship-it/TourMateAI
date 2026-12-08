import streamlit as st

# =====================================================
# TOURMATE AI - INDIA TOURISM WEBSITE
# =====================================================

st.set_page_config(
    page_title="TourMate AI",
    page_icon="🌸",
    layout="wide"
)

# =====================================================
# DESIGN
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #F8C8DC;
    color: black;
}

header {
    background-color: #F8C8DC !important;
}

[data-testid="stSidebar"] {
    background-color: black;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.navbar {
    background-color: black;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    margin-bottom: 25px;
}

.navbar h1 {
    color: #F8C8DC;
    font-size: 38px;
}

.navbar p {
    color: white;
}

.card {
    background-color: white;
    padding: 22px;
    border-radius: 15px;
    margin-bottom: 18px;
    color: black;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
}

.card h3, .card h2 {
    color: black;
}

.card p {
    color: #333333;
}

.stButton > button {
    background-color: black;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
}

.stButton > button:hover {
    background-color: #333333;
    color: #F8C8DC;
}

h1, h2, h3, h4 {
    color: black;
}

p, label {
    color: black;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# INDIA TOURISM DATABASE
# =====================================================

# Format:
# Destination: Description, Attractions, Daily Budget

raw_destinations = {

    "Andhra Pradesh": {
        "Visakhapatnam": ("Beautiful beaches and coastal attractions.",
                          ["RK Beach", "Kailasagiri", "Submarine Museum"], 2500),
        "Tirupati": ("A famous spiritual destination.",
                     ["Tirumala Temple", "Sri Padmavathi Temple"], 2500)
    },

    "Arunachal Pradesh": {
        "Tawang": ("Himalayan landscapes and monasteries.",
                   ["Tawang Monastery", "Sela Pass"], 4500),
        "Ziro": ("Scenic valleys and local culture.",
                 ["Ziro Valley", "Talley Valley"], 3500)
    },

    "Assam": {
        "Guwahati": ("Temples and the Brahmaputra River.",
                     ["Kamakhya Temple", "Umananda Island"], 3000),
        "Kaziranga": ("Wildlife and natural landscapes.",
                      ["Kaziranga National Park", "Orchid Park"], 4000)
    },

    "Bihar": {
        "Patna": ("Historical landmarks and museums.",
                  ["Golghar", "Bihar Museum"], 2500),
        "Bodh Gaya": ("An important Buddhist pilgrimage destination.",
                      ["Mahabodhi Temple", "Great Buddha Statue"], 2500)
    },

    "Chhattisgarh": {
        "Raipur": ("Cultural attractions and local heritage.",
                   ["Purkhouti Muktangan", "Nandan Van"], 2500),
        "Jagdalpur": ("Waterfalls and natural scenery.",
                      ["Chitrakote Falls", "Tirathgarh Falls"], 3500)
    },

    "Goa": {
        "Panaji": ("Beaches and coastal culture.",
                   ["Miramar Beach", "Fontainhas", "Dona Paula"], 4000),
        "Margao": ("Markets and Portuguese-era heritage.",
                   ["Margao Market", "Colva Beach"], 3500)
    },

    "Gujarat": {
        "Ahmedabad": ("Heritage architecture and local culture.",
                      ["Sabarmati Ashram", "Adalaj Stepwell"], 3000),
        "Dwarka": ("A famous coastal pilgrimage destination.",
                   ["Dwarkadhish Temple", "Bet Dwarka"], 3000)
    },

    "Haryana": {
        "Gurugram": ("Modern attractions and entertainment.",
                     ["Sultanpur National Park", "Cyber Hub"], 3500),
        "Kurukshetra": ("Historical and religious landmarks.",
                        ["Brahma Sarovar", "Krishna Museum"], 2500)
    },

    "Himachal Pradesh": {
        "Manali": ("Mountain views and adventure activities.",
                   ["Solang Valley", "Hadimba Temple", "Old Manali"], 5000),
        "Shimla": ("Colonial architecture and mountain scenery.",
                   ["Mall Road", "The Ridge", "Jakhoo Temple"], 4000)
    },

    "Jharkhand": {
        "Ranchi": ("Waterfalls and scenic landscapes.",
                   ["Hundru Falls", "Rock Garden"], 3000),
        "Deoghar": ("An important spiritual destination.",
                    ["Baba Baidyanath Temple", "Nandan Pahar"], 2500)
    },

    "Karnataka": {
        "Mysuru": ("Royal palaces and historical attractions.",
                   ["Mysore Palace", "Chamundi Hills", "Brindavan Gardens"], 3000),
        "Coorg": ("Coffee plantations and beautiful landscapes.",
                  ["Abbey Falls", "Raja's Seat", "Dubare"], 4000),
        "Hampi": ("Remarkable historical monuments.",
                  ["Virupaksha Temple", "Vittala Temple", "Stone Chariot"], 3000)
    },

    "Kerala": {
        "Munnar": ("Tea plantations and beautiful hills.",
                   ["Tea Museum", "Eravikulam National Park", "Mattupetty Dam"], 4000),
        "Alappuzha": ("Peaceful backwaters and houseboat experiences.",
                      ["Alappuzha Beach", "Backwaters", "Vembanad Lake"], 4500),
        "Kochi": ("Coastal heritage and historic streets.",
                  ["Fort Kochi", "Chinese Fishing Nets", "Mattancherry Palace"], 3500)
    },

    "Madhya Pradesh": {
        "Bhopal": ("Lakes, museums and historical attractions.",
                   ["Upper Lake", "Sanchi Stupa", "Van Vihar"], 3000),
        "Khajuraho": ("Famous historical temple architecture.",
                      ["Western Group of Temples", "Eastern Group of Temples"], 3000)
    },

    "Maharashtra": {
        "Mumbai": ("A vibrant coastal metropolis.",
                   ["Gateway of India", "Marine Drive", "Elephanta Caves"], 4000),
        "Pune": ("Historical forts and cultural attractions.",
                 ["Shaniwar Wada", "Aga Khan Palace", "Sinhagad Fort"], 3000),
        "Mahabaleshwar": ("Scenic viewpoints and green hills.",
                          ["Arthur's Seat", "Venna Lake", "Pratapgad Fort"], 3500)
    },

    "Manipur": {
        "Imphal": ("Cultural landmarks and local heritage.",
                   ["Kangla Fort", "Ima Keithel", "Loktak Lake"], 3000)
    },

    "Meghalaya": {
        "Shillong": ("Beautiful hills and waterfalls.",
                     ["Umiam Lake", "Elephant Falls", "Ward's Lake"], 3500),
        "Cherrapunji": ("Waterfalls and living root bridges.",
                        ["Nohkalikai Falls", "Mawsmai Cave", "Living Root Bridges"], 4000)
    },

    "Mizoram": {
        "Aizawl": ("Scenic hills and local culture.",
                   ["Durtlang Hills", "Mizoram State Museum"], 3000)
    },

    "Nagaland": {
        "Kohima": ("Historical landmarks and mountain scenery.",
                   ["Kohima War Cemetery", "Kisama Heritage Village"], 3500),
        "Dimapur": ("Historical ruins and cultural attractions.",
                    ["Kachari Ruins", "Diezephe Craft Village"], 3000)
    },

    "Odisha": {
        "Bhubaneswar": ("Temples and historical architecture.",
                        ["Lingaraj Temple", "Udayagiri Caves", "Dhauli"], 3000),
        "Puri": ("Famous temples and beautiful beaches.",
                 ["Jagannath Temple", "Puri Beach", "Konark Sun Temple"], 3000)
    },

    "Punjab": {
        "Amritsar": ("Sikh heritage and historical landmarks.",
                     ["Golden Temple", "Jallianwala Bagh", "Wagah Border"], 3500),
        "Chandigarh": ("Gardens and modern architecture.",
                       ["Rock Garden", "Sukhna Lake", "Rose Garden"], 3500)
    },

    "Rajasthan": {
        "Jaipur": ("Royal architecture and colorful markets.",
                   ["Hawa Mahal", "Amber Fort", "City Palace"], 4500),
        "Udaipur": ("Beautiful lakes and royal heritage.",
                    ["Lake Pichola", "City Palace", "Fateh Sagar Lake"], 5000),
        "Jaisalmer": ("Desert landscapes and historic forts.",
                      ["Jaisalmer Fort", "Sam Sand Dunes", "Gadisar Lake"], 4500)
    },

    "Sikkim": {
        "Gangtok": ("Himalayan scenery and monasteries.",
                    ["Tsomgo Lake", "Rumtek Monastery", "MG Marg"], 4500),
        "Pelling": ("Mountain views and cultural heritage.",
                    ["Pemayangtse Monastery", "Rabdentse Ruins"], 4000)
    },

    "Tamil Nadu": {
        "Chennai": ("Beaches, temples and vibrant city life.",
                    ["Marina Beach", "Kapaleeshwarar Temple", "Fort St. George"], 2000),
        "Ooty": ("Beautiful hills, tea gardens and cool weather.",
                 ["Ooty Lake", "Botanical Garden", "Doddabetta Peak"], 3500),
        "Madurai": ("Ancient temples and Tamil culture.",
                    ["Meenakshi Amman Temple", "Thirumalai Nayakkar Mahal"], 2500),
        "Kodaikanal": ("Peaceful hills and scenic lakes.",
                       ["Kodaikanal Lake", "Coaker's Walk", "Pillar Rocks"], 3500)
    },

    "Telangana": {
        "Hyderabad": ("Historic landmarks and modern attractions.",
                      ["Charminar", "Golconda Fort", "Hussain Sagar"], 3500),
        "Warangal": ("Historical temples and architectural heritage.",
                     ["Warangal Fort", "Thousand Pillar Temple"], 2500)
    },

    "Tripura": {
        "Agartala": ("Royal heritage and cultural landmarks.",
                     ["Ujjayanta Palace", "Neermahal", "Tripura Sundari Temple"], 3000)
    },

    "Uttar Pradesh": {
        "Agra": ("World-famous Mughal architecture.",
                 ["Taj Mahal", "Agra Fort", "Mehtab Bagh"], 3500),
        "Varanasi": ("Spiritual traditions along the Ganges.",
                     ["Kashi Vishwanath Temple", "Dashashwamedh Ghat", "Sarnath"], 3000),
        "Lucknow": ("Historic monuments and cultural heritage.",
                    ["Bara Imambara", "Rumi Darwaza", "Chota Imambara"], 3000)
    },

    "Uttarakhand": {
        "Nainital": ("Beautiful lakes and mountain scenery.",
                     ["Naini Lake", "Snow View Point", "Naina Devi Temple"], 3500),
        "Rishikesh": ("River landscapes and spiritual attractions.",
                      ["Ram Jhula", "Triveni Ghat", "Lakshman Jhula area"], 3000),
        "Mussoorie": ("Scenic hills and beautiful viewpoints.",
                      ["Kempty Falls", "Gun Hill", "Mall Road"], 3500)
    },

    "West Bengal": {
        "Kolkata": ("Historic architecture and cultural attractions.",
                    ["Victoria Memorial", "Howrah Bridge", "Dakshineswar Temple"], 3000),
        "Darjeeling": ("Tea gardens and Himalayan views.",
                       ["Tiger Hill", "Batasia Loop", "Darjeeling Himalayan Railway"], 4000)
    },

    # UNION TERRITORIES

    "Andaman and Nicobar Islands": {
        "Port Blair": ("Island history and beautiful beaches.",
                       ["Cellular Jail", "Corbyn's Cove", "Ross Island"], 5000),
        "Swaraj Dweep": ("Beautiful island beaches and marine scenery.",
                         ["Radhanagar Beach", "Elephant Beach"], 6000)
    },

    "Chandigarh": {
        "Chandigarh City": ("Modern architecture and beautiful gardens.",
                            ["Rock Garden", "Sukhna Lake", "Rose Garden"], 3500)
    },

    "Dadra and Nagar Haveli and Daman and Diu": {
        "Daman": ("Coastal attractions and historic forts.",
                  ["Devka Beach", "Jampore Beach", "Moti Daman Fort"], 3000),
        "Diu": ("Peaceful beaches and historic landmarks.",
                ["Nagoa Beach", "Diu Fort", "Naida Caves"], 3500)
    },

    "Delhi": {
        "New Delhi": ("India's capital and historic landmarks.",
                      ["India Gate", "Red Fort", "Qutub Minar", "Humayun's Tomb"], 3500)
    },

    "Jammu and Kashmir": {
        "Srinagar": ("Beautiful lakes and mountain scenery.",
                     ["Dal Lake", "Mughal Gardens", "Shankaracharya Temple"], 5000),
        "Gulmarg": ("Mountain landscapes and outdoor activities.",
                    ["Gulmarg Gondola", "Gulmarg Golf Course"], 5000)
    },

    "Ladakh": {
        "Leh": ("Himalayan landscapes and Buddhist heritage.",
                ["Pangong Lake", "Leh Palace", "Shanti Stupa"], 6000),
        "Nubra Valley": ("Mountain valleys and desert landscapes.",
                         ["Diskit Monastery", "Hunder Sand Dunes"], 6000)
    },

    "Lakshadweep": {
        "Kavaratti": ("Beautiful islands and clear coastal waters.",
                      ["Kavaratti Beach", "Marine Aquarium"], 7000)
    },

    "Puducherry": {
        "Puducherry City": ("French colonial heritage and coastal streets.",
                            ["Promenade Beach", "White Town", "Auroville"], 3000)
    }
}


# Convert the compact database into the format used by the features.

destinations = {}

for state, cities in raw_destinations.items():

    destinations[state] = {}

    for city, details in cities.items():

        description, places, budget = details

        destinations[state][city] = {
            "description": description,
            "places": places,
            "budget": budget
        }


# =====================================================
# NAVIGATION
# =====================================================

st.sidebar.title("🌸 TourMate AI")

page = st.sidebar.radio(
    "Explore",
    [
        "Home",
        "Explore Destinations",
        "AI Trip Planner",
        "AI Travel Assistant",
        "Budget Planner",
        "Nearby Places Finder",
        "Travel Checklist"
    ]
)


# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="navbar">
    <h1>🌸 TourMate AI</h1>
    <p>Your Smart Travel Companion Across India</p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# HOME
# =====================================================

if page == "Home":

    st.title("Welcome to TourMate AI")

    st.write(
        "Discover amazing destinations across India, "
        "plan your trips and travel smarter."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            <h3>🗺️ Explore</h3>
            <p>Discover beautiful destinations across India.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <h3>✈️ Plan</h3>
            <p>Create your personalized travel itinerary.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            <h3>💰 Budget</h3>
            <p>Estimate your travel expenses easily.</p>
        </div>
        """, unsafe_allow_html=True)

    st.subheader("Popular Indian Destinations")

    popular = ["Ooty", "Munnar", "Jaipur", "Manali"]

    cols = st.columns(4)

    for i, place in enumerate(popular):

        with cols[i]:

            st.markdown(f"""
            <div class="card">
                <h3>📍 {place}</h3>
                <p>Discover your next travel destination.</p>
            </div>
            """, unsafe_allow_html=True)


# =====================================================
# EXPLORE DESTINATIONS - UPDATED
# =====================================================

elif page == "Explore Destinations":

    st.title("🌍 Explore India")

    st.write(
        "Discover beautiful destinations across "
        "India's states and Union Territories."
    )

    # Destination search

    search = st.text_input(
        "🔍 Search for a destination",
        placeholder="Example: Ooty, Jaipur, Manali..."
    )

    # State selection

    state = st.selectbox(
        "Select a State or Union Territory",
        list(destinations.keys())
    )

    # Destination selection

    city = st.selectbox(
        "Select a Destination",
        list(destinations[state].keys())
    )

    details = destinations[state][city]

    # Destination information

    st.markdown(f"""
    <div class="card">
        <h2>📍 {city}</h2>
        <h4>{state}</h4>
        <p>{details['description']}</p>
        <p><b>Estimated Budget:</b>
        ₹{details['budget']} per person/day</p>
    </div>
    """, unsafe_allow_html=True)

    # Search results

    if search:

        st.subheader("Search Results")

        results = []

        for state_name, cities in destinations.items():

            for city_name, information in cities.items():

                if search.lower() in city_name.lower():

                    results.append(
                        (state_name, city_name, information)
                    )

        if results:

            for state_name, city_name, information in results:

                st.markdown(f"""
                <div class="card">
                    <h3>📍 {city_name}</h3>
                    <p><b>State:</b> {state_name}</p>
                    <p>{information['description']}</p>
                    <p>Estimated Budget:
                    ₹{information['budget']} per person/day</p>
                </div>
                """, unsafe_allow_html=True)

        else:

            st.warning(
                "No matching destination found. "
                "Try searching for another city."
            )

    # Popular attractions

    st.subheader("Popular Attractions")

    for place in details["places"]:

        st.markdown(f"""
        <div class="card">
            <h3>📌 {place}</h3>
        </div>
        """, unsafe_allow_html=True)


# =====================================================
# AI TRIP PLANNER
# =====================================================

elif page == "AI Trip Planner":

    st.title("✈️ AI Trip Planner")

    st.write("Create your personalized travel itinerary.")

    state = st.selectbox(
        "Choose a State",
        list(destinations.keys()),
        key="planner_state"
    )

    city = st.selectbox(
        "Choose a Destination",
        list(destinations[state].keys()),
        key="planner_city"
    )

    days = st.number_input(
        "Number of Travel Days",
        min_value=1,
        max_value=30,
        value=3
    )

    people = st.number_input(
        "Number of Travelers",
        min_value=1,
        max_value=20,
        value=2
    )

    travel_style = st.selectbox(
        "Travel Style",
        ["Budget", "Adventure", "Family", "Relaxation", "Culture"]
    )

    if st.button("Generate My Trip Plan"):

        places = destinations[state][city]["places"]

        st.subheader(f"Your {days}-Day Trip to {city}")

        for day in range(int(days)):

            place = places[day % len(places)]

            st.markdown(f"""
            <div class="card">
                <h3>Day {day + 1}</h3>
                <p>Visit {place}</p>
                <p>Travel Style: {travel_style}</p>
            </div>
            """, unsafe_allow_html=True)

        estimated_cost = (
            destinations[state][city]["budget"]
            * people
            * days
        )

        st.metric(
            "Estimated Trip Budget",
            f"₹{estimated_cost:,}"
        )

        st.success("Your trip plan has been generated!")


# =====================================================
# AI TRAVEL ASSISTANT
# =====================================================

elif page == "AI Travel Assistant":

    st.title("🤖 AI Travel Assistant")

    st.write(
        "Ask questions about destinations, travel budgets "
        "and places to visit in India."
    )

    question = st.text_input(
        "What would you like to know?"
    )

    if st.button("Ask TourMate"):

        q = question.lower()

        if "budget" in q or "cost" in q:

            st.write(
                "Your travel budget depends on your destination, "
                "number of days and travel style. "
                "Use our Budget Planner for an estimate."
            )

        else:

            matched = False

            for state_name, cities in destinations.items():

                for city_name, information in cities.items():

                    if city_name.lower() in q:

                        st.write(f"### {city_name}, {state_name}")

                        st.write(information["description"])

                        st.write("Popular attractions:")

                        for place in information["places"]:

                            st.write("- " + place)

                        st.write(
                            "Estimated daily budget: ₹"
                            + str(information["budget"])
                        )

                        matched = True
                        break

                if matched:
                    break

            if not matched:

                st.write(
                    "I am your TourMate travel assistant! "
                    "Try asking about a destination such as "
                    "Ooty, Munnar, Jaipur, Manali or Srinagar."
                )


# =====================================================
# BUDGET PLANNER
# =====================================================

elif page == "Budget Planner":

    st.title("💰 Travel Budget Planner")

    st.write("Calculate your estimated travel expenses.")

    days = st.number_input(
        "Number of Days",
        min_value=1,
        max_value=30,
        value=3
    )

    people = st.number_input(
        "Number of Travelers",
        min_value=1,
        max_value=20,
        value=2
    )

    travel = st.number_input(
        "Travel Cost Per Person (₹)",
        min_value=0,
        value=2000
    )

    hotel = st.number_input(
        "Hotel Cost Per Night (₹)",
        min_value=0,
        value=1500
    )

    food = st.number_input(
        "Food Cost Per Person Per Day (₹)",
        min_value=0,
        value=500
    )

    activities = st.number_input(
        "Activities Cost Per Person (₹)",
        min_value=0,
        value=1000
    )

    if st.button("Calculate Budget"):

        travel_total = travel * people

        hotel_total = hotel * days

        food_total = food * people * days

        activities_total = activities * people

        total = (
            travel_total
            + hotel_total
            + food_total
            + activities_total
        )

        st.subheader("Your Estimated Budget")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Total Budget", f"₹{total:,}")

        with col2:
            st.metric(
                "Per Person",
                f"₹{total // people:,}"
            )

        st.write("### Expense Breakdown")

        st.write(f"Travel: ₹{travel_total:,}")

        st.write(f"Hotel: ₹{hotel_total:,}")

        st.write(f"Food: ₹{food_total:,}")

        st.write(f"Activities: ₹{activities_total:,}")


# =====================================================
# NEARBY PLACES FINDER
# =====================================================

elif page == "Nearby Places Finder":

    st.title("📍 Nearby Places Finder")

    st.write(
        "Find popular attractions near your selected destination."
    )

    state = st.selectbox(
        "Select State",
        list(destinations.keys()),
        key="nearby_state"
    )

    city = st.selectbox(
        "Select City",
        list(destinations[state].keys()),
        key="nearby_city"
    )

    if st.button("Find Nearby Places"):

        places = destinations[state][city]["places"]

        st.subheader(f"Places near {city}")

        for place in places:

            st.markdown(f"""
            <div class="card">
                <h3>📍 {place}</h3>
            </div>
            """, unsafe_allow_html=True)

        st.info(
            "These are popular attractions associated with "
            "your selected destination. Live nearby search "
            "will be added in a future version."
        )


# =====================================================
# TRAVEL CHECKLIST
# =====================================================

elif page == "Travel Checklist":

    st.title("🧳 Travel Checklist")

    st.write("Prepare everything before your trip.")

    items = [
        "Identity Card",
        "Tickets",
        "Hotel Booking Details",
        "Mobile Phone",
        "Charger",
        "Power Bank",
        "Clothes",
        "Toiletries",
        "Medicines",
        "Water Bottle",
        "Travel Insurance"
    ]

    checked = []

    for item in items:

        if st.checkbox(item):

            checked.append(item)

    st.write(
        f"Completed: {len(checked)} / {len(items)}"
    )

    if len(checked) == len(items):

        st.success("You are ready for your trip!")


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<br>
<hr>
<center>
<p>🌸 TourMate AI | Explore India, Travel Smarter</p>
</center>
""", unsafe_allow_html=True)