"""Activity data for Little Steps Studio (all 30 activities).

Each activity is a dictionary with these fields:
number, title, category, recommended_age (list), duration, location,
materials, instructions, skills_developed, bonus_challenge, safety_note.
"""

AGE_GROUPS = ["3–4 years", "4–5 years", "5–6 years"]
LOCATION_OPTIONS = ["Indoor", "Outdoor", "Either"]
DURATION_OPTIONS = ["10 minutes", "15 minutes", "20 minutes"]
ANY_CATEGORY = "Any category"
CATEGORIES = [
    "Movement",
    "Confidence",
    "Problem-solving",
    "Independence",
    "Creativity and connection",
]

_ALL = AGE_GROUPS
_YOUNG = ["3–4 years", "4–5 years"]
_OLDER = ["4–5 years", "5–6 years"]
_OLDEST = ["5–6 years"]

ACTIVITIES = [
    # ---------------- MOVEMENT ----------------
    {
        "number": 1, "title": "Cushion Path Challenge", "category": "Movement",
        "recommended_age": _ALL, "duration": "10 minutes", "location": "Indoor",
        "materials": ["5–8 cushions or pillows", "A clear floor space"],
        "instructions": [
            "Lay the cushions in a winding path across the floor.",
            "Show your child how to step from cushion to cushion without touching the floor.",
            "Let them try, then rearrange the cushions to make a new path.",
        ],
        "skills_developed": ["Balance", "Coordination", "Following a plan"],
        "bonus_challenge": "Cross the path like a frog, a crab or on tiptoes.",
        "safety_note": "Place cushions on a non-slip floor, keep furniture away and stay close in case of wobbles.",
    },
    {
        "number": 2, "title": "Animal Parade", "category": "Movement",
        "recommended_age": _ALL, "duration": "10 minutes", "location": "Either",
        "materials": ["Just your imagination", "Optional: a toy to be the 'parade leader'"],
        "instructions": [
            "Call out an animal, such as a bunny, elephant or snake.",
            "Move around like that animal, making its sound.",
            "Take turns choosing the next animal and parade in a line.",
        ],
        "skills_developed": ["Gross motor skills", "Imagination", "Listening"],
        "bonus_challenge": "Guess the animal from movements only, with no sounds.",
        "safety_note": "Check the space is clear of hard furniture edges and toys to trip on.",
    },
    {
        "number": 3, "title": "Freeze Dance", "category": "Movement",
        "recommended_age": _ALL, "duration": "10 minutes", "location": "Indoor",
        "materials": ["Music from a speaker or phone", "Open floor space"],
        "instructions": [
            "Play a lively song and dance together.",
            "Pause the music suddenly and freeze like a statue.",
            "Start again and change the style: slow, fast, tiny or giant.",
        ],
        "skills_developed": ["Self-control", "Listening", "Body awareness"],
        "bonus_challenge": "Freeze in a pose, such as a tree or a star.",
        "safety_note": "Dance in socks only on carpet, or barefoot on a non-slip floor. Keep the volume comfortable.",
    },
    {
        "number": 4, "title": "Balloon Keep-Up", "category": "Movement",
        "recommended_age": _OLDER, "duration": "10 minutes", "location": "Indoor",
        "materials": ["1 inflated balloon (blown up by an adult)", "Clear space"],
        "instructions": [
            "An adult inflates the balloon and ties it securely.",
            "Gently tap the balloon upwards with a hand to keep it off the floor.",
            "Count how many taps you can do, then try using an elbow or a knee.",
        ],
        "skills_developed": ["Hand-eye coordination", "Counting", "Teamwork"],
        "bonus_challenge": "Keep it up together and beat your best count.",
        "safety_note": ("ADULT SUPERVISION IS REQUIRED at all times. Never let a child chew, bite, suck or "
                        "mouth the balloon, as balloon pieces are a serious choking hazard. Pick up any "
                        "popped balloon pieces immediately and throw them away."),
    },
    {
        "number": 5, "title": "Follow the Leader", "category": "Movement",
        "recommended_age": _ALL, "duration": "15 minutes", "location": "Either",
        "materials": ["Just yourselves"],
        "instructions": [
            "One person is the leader and does a movement, such as marching or clapping.",
            "Everyone else copies exactly and follows behind.",
            "Swap leaders every few minutes.",
        ],
        "skills_developed": ["Imitation", "Coordination", "Taking turns"],
        "bonus_challenge": "Link three movements together in a row.",
        "safety_note": "Choose a flat, clear area and keep the movements gentle. Avoid climbing or jumping from heights.",
    },
    {
        "number": 6, "title": "Indoor Treasure Hunt", "category": "Movement",
        "recommended_age": _OLDER, "duration": "20 minutes", "location": "Indoor",
        "materials": ["A soft toy or other 'treasure'", "Paper and crayons for clues", "A bag or box"],
        "instructions": [
            "While your child waits, hide the treasure in a safe, easy spot.",
            "Give simple clues, such as 'It's somewhere soft and you sit on it'.",
            "Follow the clues together until the treasure is found.",
        ],
        "skills_developed": ["Listening", "Thinking skills", "Gross motor skills"],
        "bonus_challenge": "Your child hides the treasure and gives you the clues.",
        "safety_note": "Hide items only at child height. Do not hide anything where climbing is needed, and keep small items out of mouths.",
    },
    # ---------------- CONFIDENCE ----------------
    {
        "number": 7, "title": "I Can Build It!", "category": "Confidence",
        "recommended_age": _ALL, "duration": "15 minutes", "location": "Indoor",
        "materials": ["Large building blocks, or empty cardboard boxes and cartons"],
        "instructions": [
            "Ask your child to build something they are proud of, like a tower or a house.",
            "Let them lead and only help when they ask.",
            "Finish by asking them to tell you about their creation.",
        ],
        "skills_developed": ["Self-belief", "Planning", "Fine motor skills"],
        "bonus_challenge": "Make it taller, or add a bridge or a door.",
        "safety_note": "Use large blocks only (no small pieces that could be swallowed). Keep the tower low enough to stay safe if it falls.",
    },
    {
        "number": 8, "title": "Try Another Way", "category": "Confidence",
        "recommended_age": _OLDER, "duration": "10 minutes", "location": "Either",
        "materials": ["A small everyday task, such as putting toys into a basket"],
        "instructions": [
            "Choose a simple task together, like carrying toys to a basket.",
            "Do it once, then ask, 'How else could we do it?'",
            "Try each new idea and cheer for every attempt, whether or not it works.",
        ],
        "skills_developed": ["Resilience", "Flexible thinking", "Positive attitude"],
        "bonus_challenge": "Find three different ways to do the same job.",
        "safety_note": "Pick a task without heavy or breakable items.",
    },
    {
        "number": 9, "title": "Little Performer", "category": "Confidence",
        "recommended_age": _YOUNG, "duration": "15 minutes", "location": "Indoor",
        "materials": ["Favourite toys or a scarf as a costume", "Chairs or cushions for an audience"],
        "instructions": [
            "Set up a small stage area with your 'audience' of toys.",
            "Invite your child to sing, dance or tell a story.",
            "Clap and cheer, then ask what they enjoyed most.",
        ],
        "skills_developed": ["Self-expression", "Confidence", "Speaking skills"],
        "bonus_challenge": "Perform a second show with a new song or idea.",
        "safety_note": "Keep the stage on the floor, not on furniture, and keep dress-up items away from the neck.",
    },
    {
        "number": 10, "title": "My Big Idea", "category": "Confidence",
        "recommended_age": _OLDEST, "duration": "20 minutes", "location": "Either",
        "materials": ["Paper", "Crayons or pencils"],
        "instructions": [
            "Ask: 'If you could invent anything, what would it be?'",
            "Let your child draw or describe their big idea.",
            "Ask questions about how it works and display the drawing proudly.",
        ],
        "skills_developed": ["Creative thinking", "Speaking up", "Self-belief"],
        "bonus_challenge": "Build a simple model of the invention from boxes.",
        "safety_note": "Use child-safe crayons and blunt-ended tools only.",
    },
    {
        "number": 11, "title": "The Brave Try", "category": "Confidence",
        "recommended_age": _YOUNG, "duration": "10 minutes", "location": "Outdoor",
        "materials": ["A safe outdoor spot such as a garden or park path"],
        "instructions": [
            "Choose one small new challenge, like balancing along a line or a chalk path.",
            "Talk about feeling a little nervous and that it's okay.",
            "Try it together and celebrate the effort, not just the result.",
        ],
        "skills_developed": ["Courage", "Balance", "Emotional awareness"],
        "bonus_challenge": "Try it again with eyes on a target ahead.",
        "safety_note": "Keep challenges at ground level. No climbing. Stay within arm's reach and check the ground for hazards.",
    },
    {
        "number": 12, "title": "Teach the Teacher", "category": "Confidence",
        "recommended_age": _ALL, "duration": "10 minutes", "location": "Indoor",
        "materials": ["Something your child knows how to do, such as a song or a game"],
        "instructions": [
            "Say, 'I'd love you to teach me something!'",
            "Let your child show you step by step.",
            "Follow their instructions and thank them for being a great teacher.",
        ],
        "skills_developed": ["Communication", "Pride", "Sequencing"],
        "bonus_challenge": "Teach it to a soft toy or another family member.",
        "safety_note": "Pick a skill that is safe to do indoors.",
    },
    # ---------------- PROBLEM-SOLVING ----------------
    {
        "number": 13, "title": "Pattern Detective", "category": "Problem-solving",
        "recommended_age": _OLDER, "duration": "10 minutes", "location": "Either",
        "materials": ["Paper shapes in 2–3 colours (cut out by an adult)", "Or large, flat cardboard pieces"],
        "instructions": [
            "Make a simple pattern, such as red, blue, red, blue.",
            "Ask your child to find the pattern and continue it.",
            "Swap roles: they make a pattern and you continue it.",
        ],
        "skills_developed": ["Pattern recognition", "Logic", "Concentration"],
        "bonus_challenge": "Try a three-part pattern, such as red, blue, yellow.",
        "safety_note": "Use large, flat pieces only. Avoid small items such as buttons, which are a choking hazard, and supervise closely.",
    },
    {
        "number": 14, "title": "Mystery Bag", "category": "Problem-solving",
        "recommended_age": _YOUNG, "duration": "10 minutes", "location": "Indoor",
        "materials": ["A cloth bag", "5 large, safe objects such as a spoon, sock or toy car"],
        "instructions": [
            "Put the objects in the bag.",
            "Your child feels one without looking and describes it.",
            "They guess what it is, then pull it out to check.",
        ],
        "skills_developed": ["Touch and senses", "Vocabulary", "Reasoning"],
        "bonus_challenge": "Swap turns: you guess from their clues!",
        "safety_note": "Use only large, smooth objects that cannot be swallowed. Avoid anything sharp.",
    },
    {
        "number": 15, "title": "What Comes Next?", "category": "Problem-solving",
        "recommended_age": _YOUNG, "duration": "15 minutes", "location": "Indoor",
        "materials": ["Everyday daily-routine items or pictures, such as a toothbrush and a pillow"],
        "instructions": [
            "Talk about a routine, such as getting ready for bed.",
            "Show or describe two steps and ask, 'What comes next?'",
            "Add more steps and let your child lead.",
        ],
        "skills_developed": ["Sequencing", "Memory", "Predicting"],
        "bonus_challenge": "Mix up the order and ask your child to fix it.",
        "safety_note": "Choose safe items only. Don't use medicines or cleaning products as props.",
    },
    {
        "number": 16, "title": "Bridge Builder", "category": "Problem-solving",
        "recommended_age": _OLDEST, "duration": "20 minutes", "location": "Indoor",
        "materials": ["2 stacks of books", "A piece of cardboard or paper", "Toy cars or figures"],
        "instructions": [
            "Place two stacks of books a short distance apart.",
            "Ask your child to make a bridge from card or paper so a toy can cross.",
            "Test it, then talk about what worked and what to change.",
        ],
        "skills_developed": ["Engineering thinking", "Experimenting", "Patience"],
        "bonus_challenge": "Make the gap wider and rebuild the bridge.",
        "safety_note": "Keep stacks low so they cannot fall on anyone, and play on the floor.",
    },
    {
        "number": 17, "title": "Sorting Champion", "category": "Problem-solving",
        "recommended_age": _YOUNG, "duration": "10 minutes", "location": "Either",
        "materials": ["A mix of safe items such as socks, spoons and soft toys", "2–3 bowls or boxes"],
        "instructions": [
            "Mix the items and set out the bowls.",
            "Ask your child to sort them by colour, size or type.",
            "Ask them to explain how they sorted.",
        ],
        "skills_developed": ["Classifying", "Comparing", "Language"],
        "bonus_challenge": "Sort again a completely different way.",
        "safety_note": "Avoid small items that can be swallowed, such as coins or beads.",
    },
    {
        "number": 18, "title": "Three Ways Challenge", "category": "Problem-solving",
        "recommended_age": _OLDEST, "duration": "15 minutes", "location": "Either",
        "materials": ["A soft ball or a rolled-up pair of socks", "A basket or box"],
        "instructions": [
            "Ask your child to get the ball into the basket in a way they choose.",
            "Then ask, 'Can you find a different way?'",
            "Keep going until you have found three ways.",
        ],
        "skills_developed": ["Creative problem-solving", "Persistence", "Coordination"],
        "bonus_challenge": "Find five ways, or try with your eyes closed.",
        "safety_note": "Use soft items only and make sure no one stands in the throwing path.",
    },
    # ---------------- INDEPENDENCE ----------------
    {
        "number": 19, "title": "Pack My Little Bag", "category": "Independence",
        "recommended_age": _OLDER, "duration": "15 minutes", "location": "Indoor",
        "materials": ["A small backpack", "Items for a pretend trip, such as a water bottle and a hat"],
        "instructions": [
            "Say you are going on a pretend trip to the park.",
            "Ask your child what they will need and let them pack the bag.",
            "Check together and talk about why they chose each item.",
        ],
        "skills_developed": ["Planning", "Responsibility", "Decision-making"],
        "bonus_challenge": "Pack for a different trip, such as a rainy day.",
        "safety_note": "Use a light bag and unbreakable items only. Never pack medicines or sharp objects.",
    },
    {
        "number": 20, "title": "Sock Detective", "category": "Independence",
        "recommended_age": _ALL, "duration": "10 minutes", "location": "Either",
        "materials": ["A pile of clean socks"],
        "instructions": [
            "Spread out several pairs of socks.",
            "Ask your child to find the matching socks like a detective.",
            "Roll or fold each pair together.",
        ],
        "skills_developed": ["Matching", "Visual discrimination", "Helping at home"],
        "bonus_challenge": "Race a timer or sort the pairs by colour.",
        "safety_note": "Use clean socks only and keep them away from the face.",
    },
    {
        "number": 21, "title": "My Little Helper", "category": "Independence",
        "recommended_age": _ALL, "duration": "20 minutes", "location": "Indoor",
        "materials": ["A small cloth", "A child-sized job such as wiping a table or watering plants with a small cup"],
        "instructions": [
            "Pick a helping job together and show how it's done.",
            "Let your child do it their own way.",
            "Say thank you and talk about how they helped the family.",
        ],
        "skills_developed": ["Responsibility", "Fine motor skills", "Pride"],
        "bonus_challenge": "Create a helper chart and add a sticker per job.",
        "safety_note": "No cleaning chemicals, hot water or breakables. Supervise closely.",
    },
    {
        "number": 22, "title": "Dress Myself", "category": "Independence",
        "recommended_age": _YOUNG, "duration": "10 minutes", "location": "Indoor",
        "materials": ["Easy clothing, such as a T-shirt, loose trousers and socks"],
        "instructions": [
            "Lay out the clothes in the order they go on.",
            "Let your child put each item on without help for as long as they can.",
            "Offer a hint only if they ask, and celebrate every step.",
        ],
        "skills_developed": ["Self-care", "Fine motor skills", "Perseverance"],
        "bonus_challenge": "Try fastening a zip or velcro strap with a little help.",
        "safety_note": "Avoid clothes with cords around the neck. Sit on the floor to prevent falls.",
    },
    {
        "number": 23, "title": "Toy Rescue Mission", "category": "Independence",
        "recommended_age": _ALL, "duration": "15 minutes", "location": "Either",
        "materials": ["Toys", "A basket or box for each type of toy"],
        "instructions": [
            "Scatter a few toys and say they are 'lost'.",
            "Ask your child to rescue them and take them home to the right box.",
            "Celebrate when every toy has a home.",
        ],
        "skills_developed": ["Tidying up", "Sorting", "Responsibility"],
        "bonus_challenge": "Make rescue signs for each box.",
        "safety_note": "Use age-suitable toys only. Keep the area free of tripping hazards.",
    },
    {
        "number": 24, "title": "My Daily Plan", "category": "Independence",
        "recommended_age": _OLDEST, "duration": "15 minutes", "location": "Indoor",
        "materials": ["Paper", "Crayons", "Optional: stickers"],
        "instructions": [
            "Talk about what happens during the day, like breakfast, play and bedtime.",
            "Let your child draw each part in order on the paper.",
            "Hang it up and use it to talk about what comes next.",
        ],
        "skills_developed": ["Time awareness", "Sequencing", "Self-management"],
        "bonus_challenge": "Add a tick when each task is done.",
        "safety_note": "Use child-safe crayons and supervise any stickers for young siblings.",
    },
    # ---------------- CREATIVITY AND CONNECTION ----------------
    {
        "number": 25, "title": "Story Chain", "category": "Creativity and connection",
        "recommended_age": _ALL, "duration": "10 minutes", "location": "Either",
        "materials": ["Just your voices"],
        "instructions": [
            "Begin a story, such as 'Once upon a time, a little bear found a key.'",
            "Take turns adding one sentence each.",
            "End the story together and give it a title.",
        ],
        "skills_developed": ["Imagination", "Listening", "Language"],
        "bonus_challenge": "Draw a picture of your favourite part.",
        "safety_note": "Keep stories gentle and calm if your child is easily frightened.",
    },
    {
        "number": 26, "title": "Draw Together", "category": "Creativity and connection",
        "recommended_age": _ALL, "duration": "20 minutes", "location": "Either",
        "materials": ["Large paper", "Crayons or washable markers"],
        "instructions": [
            "Put one big sheet between you.",
            "Take turns drawing one shape or line each.",
            "Turn the shapes into a picture and name it together.",
        ],
        "skills_developed": ["Creativity", "Turn-taking", "Fine motor skills"],
        "bonus_challenge": "Draw the same picture without talking.",
        "safety_note": "Use non-toxic, washable art supplies and don't let little ones put them in their mouths.",
    },
    {
        "number": 27, "title": "Feelings Detective", "category": "Creativity and connection",
        "recommended_age": _YOUNG, "duration": "15 minutes", "location": "Indoor",
        "materials": ["A mirror", "Paper and crayons"],
        "instructions": [
            "Make a happy, sad, surprised or sleepy face in the mirror.",
            "Ask your child to guess the feeling and copy it.",
            "Talk about a time they felt that way.",
        ],
        "skills_developed": ["Emotional awareness", "Empathy", "Vocabulary"],
        "bonus_challenge": "Draw faces for each feeling.",
        "safety_note": "Use an unbreakable mirror, or hold a mirror securely.",
    },
    {
        "number": 28, "title": "Kindness Mission", "category": "Creativity and connection",
        "recommended_age": _OLDER, "duration": "20 minutes", "location": "Either",
        "materials": ["Paper", "Crayons"],
        "instructions": [
            "Talk about what being kind means.",
            "Decide on one kind act, like making a card for a relative.",
            "Do it together and talk about how it made them feel.",
        ],
        "skills_developed": ["Empathy", "Generosity", "Social skills"],
        "bonus_challenge": "Plan one kind act for every day this week.",
        "safety_note": "Supervise any trip outside the home and keep to safe, familiar places.",
    },
    {
        "number": 29, "title": "Make Up a Game", "category": "Creativity and connection",
        "recommended_age": _OLDEST, "duration": "15 minutes", "location": "Outdoor",
        "materials": ["A soft ball", "Chalk or cones", "Open outdoor space"],
        "instructions": [
            "Choose two or three items and say you are inventing a brand new game.",
            "Decide together on the rules and how to win.",
            "Play it, and change a rule if you want to.",
        ],
        "skills_developed": ["Creativity", "Cooperation", "Negotiation"],
        "bonus_challenge": "Teach your new game to someone else.",
        "safety_note": "Play in a fenced or safe area away from roads, with an adult supervising.",
    },
    {
        "number": 30, "title": "My Happy Moments", "category": "Creativity and connection",
        "recommended_age": _ALL, "duration": "10 minutes", "location": "Indoor",
        "materials": ["Paper", "Crayons"],
        "instructions": [
            "Ask: 'What made you happy today?'",
            "Let your child draw one happy moment.",
            "Share your own happy moment and keep the drawings in a 'happy book'.",
        ],
        "skills_developed": ["Gratitude", "Emotional awareness", "Conversation"],
        "bonus_challenge": "Add one more happy moment each day for a week.",
        "safety_note": "Keep the chat calm and positive, and use child-safe crayons only. Supervise young children while they draw.",
    },
]
