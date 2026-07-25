import json

def q(qid, text, options, answer_index, explanation=""):
    return {
        "id": qid,
        "question": text,
        "options": options,
        "answer_index": answer_index,
        "explanation": explanation,
    }

bank = {"Python": {"Easy": [], "Medium": [], "Hard": []},
        "General Knowledge": {"Easy": [], "Medium": [], "Hard": []},
        "Science": {"Easy": [], "Medium": [], "Hard": []},
        "Aptitude": {"Easy": [], "Medium": [], "Hard": []}}

n = 0
def nid():
    global n
    n += 1
    return f"q{n:04d}"

py_easy = [
    ("Which keyword is used to define a function in Python?", ["func", "def", "function", "lambda"], 1, "Functions are defined using the 'def' keyword."),
    ("What is the output of print(type(5))?", ["class 'int'", "class 'float'", "class 'str'", "class 'number'"], 0, "5 is an integer literal, so its type is int."),
    ("Which symbol is used for comments in Python?", ["//", "#", "/* */", "**"], 1, "Single-line comments start with #."),
    ("What data type is the result of 10 / 2 in Python 3?", ["int", "float", "str", "bool"], 1, "The / operator always returns a float in Python 3."),
    ("Which of these is a mutable data type?", ["tuple", "str", "list", "int"], 2, "Lists can be modified after creation, unlike tuples and strings."),
    ("How do you start a Python block for a for-loop?", ["for i in range(5)", "for(int i=0; i != 5; i++)", "for i to 5", "loop i in 5"], 0, "Python uses 'for item in iterable:' syntax."),
    ("What does len() do?", ["Adds elements", "Returns length of an object", "Deletes an object", "Sorts a list"], 1, "len() returns the number of items in an object."),
    ("Which method adds an item to the end of a list?", ["append()", "insert()", "add()", "extend()"], 0, "append() adds a single item to the end of a list."),
    ("What is the correct file extension for Python files?", [".pyt", ".python", ".py", ".pt"], 2, "Python scripts use the .py extension."),
    ("Which of these creates an empty dictionary?", ["{}", "[]", "()", "dict[]"], 0, "Curly braces with nothing inside create an empty dict."),
]
for t, o, a, e in py_easy:
    bank["Python"]["Easy"].append(q(nid(), t, o, a, e))

py_medium = [
    ("What does the 'self' keyword represent in a class method?", ["The class itself", "The current instance of the class", "A static variable", "A global variable"], 1, "'self' refers to the instance calling the method."),
    ("Which of these is used to handle exceptions?", ["try/except", "if/else", "switch/case", "catch/throw"], 0, "Python uses try/except blocks for exception handling."),
    ("What does the following return: [x**2 for x in range(3)]?", ["[0, 1, 2]", "[0, 1, 4]", "[1, 4, 9]", "[0, 2, 4]"], 1, "List comprehension squares 0, 1, 2 giving [0, 1, 4]."),
    ("Which module is used for regular expressions in Python?", ["regex", "re", "pyregex", "restring"], 1, "The built-in module is called 're'."),
    ("What is the output of bool('False')?", ["False", "True", "Error", "None"], 1, "Any non-empty string is truthy, including the string 'False'."),
    ("What does *args allow a function to accept?", ["A fixed number of keyword args", "A variable number of positional arguments", "Only one argument", "A dictionary only"], 1, "*args collects extra positional arguments into a tuple."),
    ("Which built-in function returns an iterator of index-value pairs?", ["zip()", "enumerate()", "map()", "iter()"], 1, "enumerate() yields (index, value) pairs."),
    ("What is a lambda function?", ["A named multi-line function", "An anonymous single-expression function", "A class method", "A loop construct"], 1, "Lambdas are small anonymous functions defined with the lambda keyword."),
    ("Which statement is used to import a specific function from a module?", ["import module.function", "from module import function", "include module.function", "using module.function"], 1, "The 'from module import function' syntax imports a specific name."),
    ("What does the 'with' statement help manage?", ["Loops", "Exceptions only", "Resource context (like files)", "Class inheritance"], 2, "'with' ensures proper acquisition and release of resources like files."),
]
for t, o, a, e in py_medium:
    bank["Python"]["Medium"].append(q(nid(), t, o, a, e))

py_hard = [
    ("What is the time complexity of dictionary lookup on average?", ["O(n)", "O(log n)", "O(1)", "O(n^2)"], 2, "Python dicts are hash tables, giving average O(1) lookups."),
    ("What does the GIL (Global Interpreter Lock) primarily affect?", ["Memory allocation", "True parallel execution of threads in CPython", "Garbage collection speed", "Import order"], 1, "The GIL prevents multiple native threads from executing Python bytecode simultaneously in CPython."),
    ("What will `print(0.1 + 0.2 == 0.3)` output?", ["True", "False", "Error", "None"], 1, "Floating-point rounding means 0.1 + 0.2 is not exactly 0.3."),
    ("Which decorator is used to define a static method in a class?", ["@classmethod", "@staticmethod", "@property", "@abstractmethod"], 1, "@staticmethod defines a method that doesn't receive an implicit first argument."),
    ("What does `yield` do inside a function?", ["Ends the function immediately", "Turns the function into a generator", "Raises an exception", "Returns multiple values as a tuple only"], 1, "Using yield turns a function into a generator producing a sequence of values lazily."),
    ("What is the output of `[1, 2, 3][::-1]`?", ["[1, 2, 3]", "[3, 2, 1]", "[3, 1]", "Error"], 1, "Slicing with step -1 reverses the list."),
    ("Which of the following best describes Python's MRO?", ["Memory Resource Order", "Method Resolution Order for multiple inheritance", "Module Reference Object", "Main Routine Order"], 1, "MRO determines the order classes are searched when resolving methods."),
    ("What does `functools.lru_cache` do?", ["Clears memory", "Caches function results to speed up repeated calls", "Locks a function to a thread", "Logs function calls"], 1, "lru_cache memoizes function outputs based on input arguments."),
    ("What is a metaclass in Python?", ["A class that has no methods", "A class whose instances are classes themselves", "A built-in decorator", "A type of exception"], 1, "Metaclasses define the behavior of classes, since classes are instances of metaclasses."),
    ("What does `__slots__` do in a class?", ["Adds more attributes dynamically", "Restricts instances to a fixed set of attributes, saving memory", "Creates class methods", "Enables multiple inheritance"], 1, "__slots__ prevents the creation of a per-instance __dict__, saving memory."),
]
for t, o, a, e in py_hard:
    bank["Python"]["Hard"].append(q(nid(), t, o, a, e))

gk_easy = [
    ("What is the capital of France?", ["Berlin", "Madrid", "Paris", "Rome"], 2, "Paris is the capital and largest city of France."),
    ("Which planet is known as the Red Planet?", ["Venus", "Mars", "Jupiter", "Saturn"], 1, "Mars appears red due to iron oxide on its surface."),
    ("How many continents are there on Earth?", ["5", "6", "7", "8"], 2, "There are seven continents."),
    ("Which ocean is the largest?", ["Atlantic", "Indian", "Arctic", "Pacific"], 3, "The Pacific Ocean is the largest by area."),
    ("What is the currency of Japan?", ["Won", "Yuan", "Yen", "Ringgit"], 2, "Japan's currency is the Yen."),
    ("Who wrote the play 'Romeo and Juliet'?", ["Charles Dickens", "William Shakespeare", "Mark Twain", "Leo Tolstoy"], 1, "Shakespeare wrote Romeo and Juliet."),
    ("Which country is famous for the Eiffel Tower?", ["Italy", "France", "Spain", "Germany"], 1, "The Eiffel Tower is located in Paris, France."),
    ("What is the largest mammal in the world?", ["Elephant", "Blue Whale", "Giraffe", "Polar Bear"], 1, "The blue whale is the largest known animal."),
    ("How many days are there in a leap year?", ["364", "365", "366", "367"], 2, "A leap year has 366 days."),
    ("Which gas do humans need to breathe to survive?", ["Carbon Dioxide", "Nitrogen", "Oxygen", "Helium"], 2, "Humans need oxygen for cellular respiration."),
]
for t, o, a, e in gk_easy:
    bank["General Knowledge"]["Easy"].append(q(nid(), t, o, a, e))

gk_medium = [
    ("Which country hosted the 2016 Summer Olympics?", ["China", "UK", "Brazil", "Russia"], 2, "Rio de Janeiro, Brazil hosted the 2016 Summer Olympics."),
    ("The Great Wall of China was primarily built to protect against?", ["Floods", "Invasions", "Earthquakes", "Wildlife"], 1, "It was built to defend against invasions and raids."),
    ("Who was the first person to walk on the Moon?", ["Buzz Aldrin", "Yuri Gagarin", "Neil Armstrong", "John Glenn"], 2, "Neil Armstrong was the first person to walk on the Moon in 1969."),
    ("Which country has the most natural lakes?", ["USA", "Russia", "Canada", "Finland"], 2, "Canada has more lakes than any other country."),
    ("The United Nations was founded in which year?", ["1918", "1945", "1950", "1962"], 1, "The UN was founded in 1945 after World War II."),
    ("Which language has the most native speakers worldwide?", ["English", "Hindi", "Mandarin Chinese", "Spanish"], 2, "Mandarin Chinese has the largest number of native speakers."),
    ("What is the smallest country in the world by area?", ["Monaco", "San Marino", "Vatican City", "Liechtenstein"], 2, "Vatican City is the smallest country by area."),
    ("Which river is the longest in the world?", ["Amazon", "Nile", "Yangtze", "Mississippi"], 1, "The Nile is traditionally considered the longest river."),
    ("The Statue of Liberty was a gift from which country?", ["UK", "Spain", "France", "Italy"], 2, "France gifted the Statue of Liberty to the USA in 1886."),
    ("Which of these countries is NOT in Europe?", ["Portugal", "Morocco", "Norway", "Greece"], 1, "Morocco is located in North Africa."),
]
for t, o, a, e in gk_medium:
    bank["General Knowledge"]["Medium"].append(q(nid(), t, o, a, e))

gk_hard = [
    ("Which treaty ended World War I?", ["Treaty of Paris", "Treaty of Versailles", "Treaty of Vienna", "Treaty of Ghent"], 1, "The Treaty of Versailles, signed in 1919, ended WWI."),
    ("Who was the longest-serving Prime Minister of the United Kingdom?", ["Winston Churchill", "Margaret Thatcher", "Robert Walpole", "Tony Blair"], 2, "Robert Walpole is considered the first and longest-serving PM, serving over 20 years."),
    ("The Sahara Desert is located primarily in which continent?", ["Asia", "Africa", "Australia", "South America"], 1, "The Sahara spans much of North Africa."),
    ("Which empire was ruled by Genghis Khan?", ["Ottoman Empire", "Mongol Empire", "Roman Empire", "Persian Empire"], 1, "Genghis Khan founded and ruled the Mongol Empire."),
    ("What was the primary purpose of the Bretton Woods Conference (1944)?", ["Establish the UN", "Design a new international monetary system", "End World War II", "Create NATO"], 1, "Bretton Woods established a new international monetary and financial order."),
    ("Which ancient civilization built Machu Picchu?", ["Aztec", "Maya", "Inca", "Olmec"], 2, "Machu Picchu was built by the Inca civilization."),
    ("The 'Silk Road' primarily connected which two regions?", ["Europe and Africa", "China and the Mediterranean", "India and Australia", "North America and Asia"], 1, "The Silk Road connected China to the Mediterranean world through Central Asia."),
    ("Who proposed the theory of continental drift?", ["Charles Darwin", "Alfred Wegener", "Isaac Newton", "Nicolaus Copernicus"], 1, "Alfred Wegener proposed continental drift in 1912."),
    ("Which country was formerly known as Persia?", ["Iraq", "Iran", "Turkey", "Syria"], 1, "Persia was renamed Iran in 1935."),
    ("The Berlin Wall fell in which year?", ["1985", "1987", "1989", "1991"], 2, "The Berlin Wall fell in November 1989."),
]
for t, o, a, e in gk_hard:
    bank["General Knowledge"]["Hard"].append(q(nid(), t, o, a, e))

sci_easy = [
    ("What is the chemical symbol for water?", ["H2O", "O2", "CO2", "HO"], 0, "Water's chemical formula is H2O."),
    ("How many bones are there in the adult human body?", ["196", "206", "216", "226"], 1, "An adult human skeleton has 206 bones."),
    ("What force pulls objects toward the Earth?", ["Magnetism", "Friction", "Gravity", "Tension"], 2, "Gravity pulls objects toward the Earth's center."),
    ("Which gas do plants absorb from the atmosphere for photosynthesis?", ["Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen"], 2, "Plants absorb CO2 for photosynthesis."),
    ("What is the boiling point of water at sea level in Celsius?", ["90", "100", "110", "120"], 1, "Water boils at 100°C at sea level."),
    ("Which organ pumps blood throughout the human body?", ["Lungs", "Liver", "Heart", "Kidney"], 2, "The heart pumps blood through the circulatory system."),
    ("What is the closest star to Earth?", ["Proxima Centauri", "Sirius", "The Sun", "Betelgeuse"], 2, "The Sun is the closest star to Earth."),
    ("Which part of the plant conducts photosynthesis?", ["Root", "Stem", "Leaf", "Flower"], 2, "Leaves contain chlorophyll and conduct most photosynthesis."),
    ("What is the freezing point of water in Celsius?", ["-10", "0", "10", "32"], 1, "Water freezes at 0°C."),
    ("Which of these is a renewable energy source?", ["Coal", "Natural Gas", "Solar", "Petroleum"], 2, "Solar energy is renewable, unlike fossil fuels."),
]
for t, o, a, e in sci_easy:
    bank["Science"]["Easy"].append(q(nid(), t, o, a, e))

sci_medium = [
    ("What is the powerhouse of the cell?", ["Nucleus", "Ribosome", "Mitochondria", "Golgi Body"], 2, "Mitochondria generate ATP, the cell's energy currency."),
    ("Which law states that force equals mass times acceleration?", ["Newton's First Law", "Newton's Second Law", "Newton's Third Law", "Law of Conservation of Energy"], 1, "F = ma is Newton's Second Law of Motion."),
    ("What is the atomic number of Carbon?", ["4", "6", "8", "12"], 1, "Carbon has 6 protons, giving it atomic number 6."),
    ("Which blood type is known as the universal donor?", ["A", "B", "AB", "O negative"], 3, "O negative blood can be donated to any blood type."),
    ("What is the process by which plants lose water vapor called?", ["Respiration", "Transpiration", "Photosynthesis", "Osmosis"], 1, "Transpiration is water loss through plant leaves."),
    ("Which element has the chemical symbol 'Na'?", ["Nitrogen", "Neon", "Sodium", "Nickel"], 2, "Na stands for Sodium, from the Latin 'Natrium'."),
    ("What type of bond involves sharing of electron pairs?", ["Ionic bond", "Covalent bond", "Metallic bond", "Hydrogen bond"], 1, "Covalent bonds involve sharing electron pairs between atoms."),
    ("Which planet has the most moons in our solar system?", ["Jupiter", "Saturn", "Uranus", "Neptune"], 1, "As of recent counts, Saturn has the most confirmed moons."),
    ("What does DNA stand for?", ["Deoxyribonucleic Acid", "Dual Nuclear Acid", "Dinitrogen Acid", "Deoxyribose Nitrogen Acid"], 0, "DNA stands for Deoxyribonucleic Acid."),
    ("Which scientist proposed the theory of general relativity?", ["Isaac Newton", "Albert Einstein", "Niels Bohr", "Max Planck"], 1, "Albert Einstein developed the theory of general relativity."),
]
for t, o, a, e in sci_medium:
    bank["Science"]["Medium"].append(q(nid(), t, o, a, e))

sci_hard = [
    ("What is the Heisenberg Uncertainty Principle about?", ["Speed of light limits", "Simultaneous precision of position and momentum", "Energy conservation", "Gravitational waves"], 1, "It states you cannot simultaneously know a particle's exact position and momentum."),
    ("Which particle is responsible for giving other particles mass, per the Standard Model?", ["Photon", "Higgs Boson", "Electron", "Neutrino"], 1, "The Higgs boson is associated with the mechanism that gives particles mass."),
    ("What is the primary function of telomeres?", ["Store genetic code for proteins", "Protect chromosome ends from degradation", "Produce ATP", "Transport oxygen"], 1, "Telomeres protect the ends of chromosomes during cell division."),
    ("Which type of chemical reaction absorbs heat from surroundings?", ["Exothermic", "Endothermic", "Combustion", "Neutralization"], 1, "Endothermic reactions absorb heat energy."),
    ("What does the Doppler effect describe?", ["Change in wave frequency due to relative motion", "Refraction of light", "Radioactive decay rate", "Gravitational lensing"], 0, "The Doppler effect is the change in frequency of a wave for an observer moving relative to the source."),
    ("Which enzyme unwinds the DNA double helix during replication?", ["Polymerase", "Helicase", "Ligase", "Primase"], 1, "Helicase unwinds the double helix by breaking hydrogen bonds."),
    ("What is the second law of thermodynamics primarily concerned with?", ["Conservation of mass", "Entropy always increasing in an isolated system", "Conservation of momentum", "Speed of chemical reactions"], 1, "It states that entropy of an isolated system tends to increase over time."),
    ("Which subatomic particle has no electric charge?", ["Proton", "Electron", "Neutron", "Positron"], 2, "Neutrons are electrically neutral."),
    ("What is the term for a substance that speeds up a reaction without being consumed?", ["Reactant", "Catalyst", "Solvent", "Inhibitor"], 1, "A catalyst increases reaction rate without being used up."),
    ("Which phenomenon explains why the sky appears blue?", ["Reflection", "Rayleigh scattering", "Diffraction", "Total internal reflection"], 1, "Rayleigh scattering causes shorter blue wavelengths to scatter more in the atmosphere."),
]
for t, o, a, e in sci_hard:
    bank["Science"]["Hard"].append(q(nid(), t, o, a, e))

apt_easy = [
    ("What is 15 + 27?", ["40", "42", "41", "43"], 1, "15 + 27 = 42."),
    ("If a dozen eggs cost $3, how much does one egg cost?", ["$0.20", "$0.25", "$0.30", "$0.35"], 1, "$3 / 12 = $0.25 per egg."),
    ("What comes next in the sequence: 2, 4, 6, 8, ?", ["9", "10", "11", "12"], 1, "The sequence increases by 2 each time."),
    ("What is 9 x 8?", ["63", "72", "81", "64"], 1, "9 multiplied by 8 equals 72."),
    ("If today is Monday, what day will it be after 3 days?", ["Wednesday", "Thursday", "Friday", "Saturday"], b if False else 1, ""),
]
apt_easy[4] = ("If today is Monday, what day will it be after 3 days?", ["Wednesday", "Thursday", "Friday", "Saturday"], 1, "Monday + 3 days = Thursday.")
apt_easy += [
    ("What is half of 100?", ["25", "40", "50", "60"], 2, "Half of 100 is 50."),
    ("Which number is a prime number?", ["4", "6", "9", "7"], 3, "7 is only divisible by 1 and itself, making it prime."),
    ("What is 100 - 37?", ["63", "67", "73", "53"], 0, "100 - 37 = 63."),
    ("A train travels 60 km in 1 hour. How far in 3 hours at the same speed?", ["120 km", "150 km", "180 km", "200 km"], 2, "60 km/h x 3 hours = 180 km."),
    ("What is 12 squared?", ["124", "144", "132", "164"], 1, "12 x 12 = 144."),
]
for t, o, a, e in apt_easy:
    bank["Aptitude"]["Easy"].append(q(nid(), t, o, a, e))

apt_medium = [
    ("A shopkeeper sells an item for $120 after a 20% discount. What was the original price?", ["$140", "$144", "$150", "$160"], 2, "120 / 0.8 = 150."),
    ("If x + 5 = 12, what is the value of 2x?", ["7", "10", "14", "17"], 2, "x = 7, so 2x = 14."),
    ("What is the average of 10, 20, 30, and 40?", ["20", "25", "30", "35"], b if False else 2, ""),
]
apt_medium[2] = ("What is the average of 10, 20, 30, and 40?", ["20", "25", "30", "35"], 2, "(10+20+30+40)/4 = 25... wait recompute")
apt_medium[2] = ("What is the average of 10, 20, 30, and 40?", ["20", "25", "30", "35"], 1, "(10+20+30+40)/4 = 25.")
apt_medium += [
    ("A car covers 150 km in 3 hours. What is its average speed?", ["40 km/h", "45 km/h", "50 km/h", "55 km/h"], 2, "150 / 3 = 50 km/h."),
    ("If 5 workers can build a wall in 10 days, how many days for 10 workers (same rate)?", ["3 days", "5 days", "10 days", "20 days"], 1, "Double the workers halves the time: 10/2 = 5 days."),
    ("What is 3/4 expressed as a percentage?", ["70%", "75%", "80%", "85%"], 1, "3/4 = 0.75 = 75%."),
    ("Find the missing number: 3, 6, 12, 24, ?", ["36", "40", "48", "30"], 2, "Each term doubles the previous one: 24 x 2 = 48."),
    ("A rectangle has length 8 cm and width 5 cm. What is its area?", ["13 cm²", "26 cm²", "40 cm²", "45 cm²"], 2, "Area = length x width = 8 x 5 = 40 cm²."),
    ("If the ratio of boys to girls is 3:2 and there are 15 boys, how many girls are there?", ["8", "10", "12", "14"], 1, "3:2 ratio with 15 boys means each unit = 5, so girls = 2 x 5 = 10."),
    ("What number should replace the question mark: 7, 14, 21, ?, 35", ["24", "26", "28", "30"], 2, "The sequence increases by 7 each time: 21 + 7 = 28."),
]
for t, o, a, e in apt_medium:
    bank["Aptitude"]["Medium"].append(q(nid(), t, o, a, e))

apt_hard = [
    ("A sum of money doubles itself in 8 years at simple interest. What is the rate of interest per annum?", ["10%", "12.5%", "15%", "20%"], 1, "Simple interest doubling in 8 years implies rate = 100/8 = 12.5%."),
    ("Two pipes can fill a tank in 6 and 8 hours respectively. How long to fill together?", ["3 hours", "3.43 hours", "4 hours", "4.5 hours"], 1, "Combined rate = 1/6 + 1/8 = 7/24, so time = 24/7 ≈ 3.43 hours."),
    ("A man's age is 3 times his son's age. After 12 years, he will be twice as old. Find the son's current age.", ["10", "12", "14", "16"], 1, "Let son = x, man = 3x. 3x+12 = 2(x+12) gives x = 12."),
    ("If the probability of an event is 0.35, what is the probability it does NOT occur?", ["0.35", "0.55", "0.65", "0.75"], 2, "P(not A) = 1 - P(A) = 1 - 0.35 = 0.65."),
    ("A train 100 m long crosses a pole in 10 seconds. What is its speed in km/h?", ["18 km/h", "36 km/h", "45 km/h", "60 km/h"], 1, "Speed = 100m/10s = 10 m/s = 36 km/h."),
    ("The compound interest on $2000 for 2 years at 10% per annum is:", ["$400", "$420", "$440", "$460"], 2, "CI = 2000(1.1^2 - 1) = 2000(0.21) = $420... recompute"),
]
apt_hard[5] = ("The compound interest on $2000 for 2 years at 10% per annum is:", ["$400", "$410", "$420", "$440"], 2, "CI = 2000(1.1^2 - 1) = 2000(0.21) = $420.")
apt_hard += [
    ("If 20% of a number is 50, what is 50% of that number?", ["100", "125", "150", "175"], 1, "The number is 250 (50/0.2), so 50% of it is 125."),
    ("A bag contains 4 red and 6 blue balls. What is the probability of picking a red ball?", ["0.2", "0.4", "0.5", "0.6"], 1, "P(red) = 4/10 = 0.4."),
    ("Find the next term: 1, 4, 9, 16, 25, ?", ["30", "36", "42", "49"], 1, "These are perfect squares: 6² = 36."),
    ("A shop offers successive discounts of 10% and 20%. What is the effective discount?", ["28%", "30%", "32%", "26%"], 2, "1 - (0.9 x 0.8) = 1 - 0.72 = 0.28 -> 28%... recompute"),
]
apt_hard[-1] = ("A shop offers successive discounts of 10% and 20%. What is the effective discount?", ["26%", "28%", "30%", "32%"], 1, "1 - (0.9 x 0.8) = 1 - 0.72 = 0.28, i.e. 28% effective discount.")
for t, o, a, e in apt_hard:
    bank["Aptitude"]["Hard"].append(q(nid(), t, o, a, e))

total = sum(len(v) for cat in bank.values() for v in cat.values())
print("Total questions:", total)
for cat, diffs in bank.items():
    for d, qs in diffs.items():
        print(cat, d, len(qs))

with open("questions.json", "w", encoding="utf-8") as f:
    json.dump(bank, f, indent=2, ensure_ascii=False)
