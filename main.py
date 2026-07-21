from dataclasses import dataclass

@dataclass
class State:
    name: str
    """The human-readable name of this state"""
    abbr: str
    """The two letter abbreviation for this state. Used as the look/key/id for everything else"""
    facts: list[str]
    """Some fun facts about this state"""
    borders: list[str]
    """A list of the _abbreviations_ of the States that this state borders"""


# Not exhaustive
# Only care about Tennessee
#
# This mimics some "API", "Database", "Service", "File". Pretend
# that we got this data somehow and we want to _transform_ it
# into something we can use
#
dict_list = [
    {
        "name": "Tennessee",
        "abbreviation": "TN",
        "facts": [
            "Tennessee is the only state where you can legally challenge a stranger to a banjo duel to settle a property dispute.",
            "The Nashville skyline was originally designed to look like a giant guitar pick from space.",
            "Tennessee whiskey must, by law, be sipped while squinting thoughtfully into the distance.",
            "Memphis has a secret ordinance requiring all BBQ sauce recipes to be whispered, never written down.",
            "The Great Smoky Mountains are named for the persistent fog of a thousand simultaneous campfires that never actually stopped burning since 1890."
        ],
        "borders": ["KY", "VA", "NC", "GA", "AL", "MS", "AR", "MO"]
    },
    {
        "name": "Kentucky",
        "abbreviation": "KY",
        "facts": [
            "Kentucky horses are legally required to have better dental insurance than most residents.",
            "The Bourbon Trail is technically a sovereign nation under United Nations maritime law.",
            "Fried chicken was invented in Kentucky by a colonel who was never actually in the military, just very well-dressed.",
            "Mammoth Cave is rumored to connect directly to a parallel Kentucky where the bluegrass is blue."
        ],
        "borders": ["TN","VA", "MO"]
    },
    {
        "name": "Virginia",
        "abbreviation": "VA",
        "facts": [
            "Virginia is technically two states stacked on top of each other, but only one is allowed to talk at a time.",
            "The Pentagon was originally designed as a five-sided fidget spinner and later repurposed.",
            "Virginia peanuts are legally classified as a luxury vehicle in three neighboring counties.",
            "Colonial Williamsburg residents are contractually obligated to be startled by modern technology at all times.",
            "Virginia is for lovers, which is why the DMV plays soft jazz."
        ],
        "borders": ["NC", "TN", "KY"]
    },
    {
        "name": "North Carolina",
        "abbreviation": "NC",
        "facts": [
            "The Wright Brothers first flew in North Carolina because South Carolina refused to share its wind.",
            "North Carolina barbecue sauce comes in two rival flavors, and diplomats are still trying to broker peace.",
            "The state legislature once passed a law requiring all lighthouses to sing at dusk, but nobody remembers repealing it.",
            "Krispy Kreme's 'Hot Now' sign is visible from low Earth orbit."
        ],
        "borders": ["VA", "TN", "GA"]
    },
    {
        "name": "Georgia",
        "abbreviation": "GA",
        "facts": [
            "Georgia peaches are grown facing exclusively toward Atlanta out of respect.",
            "The state legally recognizes sweet tea as a form of currency in rural gas stations.",
            "Coca-Cola's original recipe is stored in a vault guarded by a peach the size of a Buick.",
            "Savannah's ghost tours are unionized and take scheduled breaks at 9pm sharp."
        ],
        "borders": ["TN", "NC", "AL"]
    },
    {
        "name": "Alabama",
        "abbreviation": "AL",
        "facts": [
            "Alabama's state motto translates roughly to 'we will absolutely bring up the 2009 national championship.'",
            "Rocket engineers in Huntsville are legally required to say 'that's rocket science' at least once per meeting.",
            "The Alabama-Auburn rivalry is visible from space as two faint, dueling color auras.",
            "Mobile invented Mardi Gras and has been quietly annoyed about the New Orleans credit ever since."
        ],
        "borders": ["TN", "GA", "MS"]
    },
    {
        "name": "Mississippi",
        "abbreviation": "MS",
        "facts": [
            "The Mississippi River is technically just a very long, very wet state park.",
            "Mississippi invented the teddy bear after a bear reportedly filed a strongly worded complaint.",
            "Blues music was invented in Mississippi as a way to complain melodically about the humidity.",
            "Catfish are considered honorary state legislators in three counties."
        ],
        "borders": ["TN", "AL", "AR"]
    },
    {
        "name": "Arkansas",
        "abbreviation": "AR",
        "facts": [
            "Arkansas is the only state whose name has two accepted pronunciations, both of which are wrong to somebody.",
            "The Crater of Diamonds State Park lets visitors keep what they find, which has led to at least one unofficial state gemstone economy.",
            "Bill Clinton's saxophone is enshrined in a small, dimly lit museum wing that plays smooth jazz on a loop.",
            "Arkansas hot springs are rumored to grant one free complaint about Arkansas per visit."
        ],
        "borders": ["MO", "TN", "MS"]
    },
    {
        "name": "Missouri",
        "abbreviation": "MO",
        "facts": [
            "Missouri is called the 'Show Me State' because residents legally require visual proof before believing anything, including the weather.",
            "The Gateway Arch was originally twice as tall before Kansas politely asked it to tone it down.",
            "Missouri is pronounced two different ways depending on which side of the state you're standing on, and both sides think the other is doing it wrong.",
            "Ted Drewes frozen custard is thick enough to be classified as a load-bearing dessert.",
            "St. Louis toasted ravioli was invented by accident and nobody has apologized since."
        ],
        "borders": ["KY", "TN", "AR"]
    }
]


def map_dict_to_state(data: dict) -> State:
    return State(
        abbr=data.get('abbreviation', "UNKNOWN"),
        name=data.get("name", "UNKNOWN NAME"),
        facts=data.get("facts", []),
        borders=data.get("borders", [])
    )


# We change our expectation from a list of states to a dict<str, State> so we
# can O(1) get the item at the ID instead of needing to find it
def get_bordering_states(stateId: str, states: dict[str, State]) -> list[State] | None:
    state = states.get(stateId, None)
    if not state:
        return state
    
    return [states.get(id) for id in state.borders]

def get_fun_facts(stateId: str, states: dict[str, State]) -> list[str] | None:
    state = states.get(stateId, None)

    if not state:
        return state
    
    return state.facts
    

def main():
    #
    # State is our "Model", the shape our what _We_ decided our data will look
    # like, not that _dirty_ dict_list from some random source.
    #
    # We want some way to transfrom the List of Dictionaries into a list of State
    # objects so our IDE makes it nice and easy for us to know what is going on
    #
    states: list[State] = []

    # You can iterate over every item in the list
    for data in dict_list:
        # and append onto the list 
        states.append(map_dict_to_state(data))
    # print(states)
    
    # Or you can get fancy
    states = [map_dict_to_state(data) for data in dict_list]

    # print(states)

    # Make it into a dict!
    state_hash = {state.abbr: state for state in states}

    #
    # What do we want to be able to do?
    #
    target_state = "TN" # abbr is the Unique ID that we care about
    fun_facts_about_my_state = get_fun_facts(target_state, state_hash)
    print(fun_facts_about_my_state)
    bordering_states = get_bordering_states(target_state, state_hash)
    print(bordering_states)
    fun_facts_about_bordering_states = [get_bordering_states(state.abbr, state_hash) for state in bordering_states]
    print(fun_facts_about_bordering_states)


if __name__ == "__main__":
    main()
