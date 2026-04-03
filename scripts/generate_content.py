from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw_questions"
LEVELS_DIR = ROOT / "levels"
TEACHER_DIR = ROOT / ".teacher"

LEVEL_TOPICS = {
    1: "print, input, strings, and simple variables",
    2: "comparisons, booleans, and simple if statements",
    3: "if/elif/else logic and multiple conditions",
    4: "loops, counters, and repetition",
    5: "strings, slicing, and text tools",
    6: "lists, indexing, and collection work",
    7: "functions, parameters, and returns",
    8: "dictionaries, sets, and counting",
    9: "files, exceptions, and safe input",
    10: "small console project composition",
    11: "algorithmic thinking and recursion basics",
    12: "comprehensions, generators, and decorators",
    13: "super level: classes, methods, and state",
    14: "super level: composition, validation, and OOP refactoring",
    15: "super level: mini-project architecture and data processing",
}

LEVEL_TASKS = {
    1: [("Greeting Poster", "Print a greeting with the student's name."), ("Name Echo", "Read a name and answer with a friendly sentence."), ("Two Number Sum", "Read two numbers and print their total."), ("Input Converter", "Turn text input into a number before using it."), ("Sentence Builder", "Format a sentence with two variables."), ("Age Message", "Show a message based on an age value."), ("Animal Fan", "Print a favourite animal card."), ("Word Repeater", "Repeat one word several times in a clean layout."), ("Weather Note", "Print a temperature message from input."), ("Math Line", "Display the result of a small arithmetic expression.")],
    2: [("Number Compare", "Compare two numbers and print the larger one."), ("Pass Check", "Report if a score is enough to pass."), ("Even Or Odd", "Decide if a number is even or odd."), ("Bigger Smaller", "Print a relation between two values."), ("Mini Calculator", "Choose an operation with if statements."), ("Yes No Gate", "Handle a yes or no answer safely."), ("Age Range", "Check if age is inside a valid range."), ("Score Threshold", "Print different feedback for score bands."), ("Password Match", "Compare two text values for equality."), ("Traffic Light", "React to red, yellow, or green.")],
    3: [("Grade Classifier", "Turn a numeric score into a grade message."), ("Weather Advice", "Give advice from weather conditions."), ("Ticket Price", "Set ticket price from age bands."), ("Discount Rule", "Choose a shop discount from several conditions."), ("RPS Judge", "Decide who wins in rock-paper-scissors."), ("Menu Choice", "React to several menu options."), ("Weekday Or Weekend", "Classify a day name."), ("Quiz Round", "Check one quiz answer and print feedback."), ("Number Sign", "Tell if a number is negative, zero, or positive."), ("Input Validator", "Accept input only when several conditions pass.")],
    4: [("Count To N", "Use a loop to print numbers to N."), ("Running Sum", "Add numbers inside a loop."), ("Table Slice", "Print part of a multiplication table."), ("Guess Loop", "Keep asking until the answer is correct."), ("Menu Until Exit", "Repeat a menu until the user chooses exit."), ("Star Pattern", "Draw a simple triangle of stars."), ("Largest Finder", "Track the largest number from several inputs."), ("Countdown", "Print a text countdown."), ("Point Collector", "Accumulate points over several rounds."), ("Loop Game", "Build a tiny loop-based mini game.")],
    5: [("Vowel Counter", "Count vowels in a short text."), ("Reverse Text", "Reverse a word or sentence."), ("Palindrome Check", "Check if cleaned text reads the same backward."), ("Space Cleaner", "Reduce extra spaces in input text."), ("Word Length", "Show the length of each word."), ("Letter Replacer", "Replace selected letters in text."), ("Edge Characters", "Print the first and last character."), ("Sentence Split", "Split a sentence into words."), ("Title Formatter", "Convert text to title style."), ("Secret Mask", "Hide letters except a few visible ones.")],
    6: [("List Average", "Calculate the average of numbers in a list."), ("Max Min Report", "Find the smallest and largest numbers."), ("Simple Deduper", "Build a list without duplicates."), ("Shopping List", "Collect and display shopping items."), ("Positives Negatives", "Count positive and negative values."), ("List Merge", "Combine two lists into one result."), ("Find Index", "Search for an item and report its index."), ("Manual Filter", "Keep only values that pass a rule."), ("Sorted View", "Show the same data in sorted order."), ("Movie Collector", "Store and display favourite movies.")],
    7: [("Greeting Function", "Write a function that returns a greeting."), ("Function Calculator", "Split calculator operations into functions."), ("Value Validator", "Create a reusable validation function."), ("Score Summary", "Use functions to summarize scores."), ("Text Cleanup", "Move cleanup logic into helper functions."), ("Number Classifier", "Return labels from a classifier function."), ("Dice Wrapper", "Wrap random dice logic in a function."), ("Menu App", "Use functions for each menu action."), ("Helper Refactor", "Break one long script into helper functions."), ("Logic Split", "Separate input, processing, and output functions.")],
    8: [("Letter Counter", "Count letters with a dictionary."), ("Inventory Tracker", "Track quantities by item name."), ("Word Frequency", "Build a word frequency table."), ("Marks Dictionary", "Store students and marks in a dictionary."), ("Unique Words", "Use a set to collect unique words."), ("Phone Book", "Look up names in a phone book."), ("Vote Counter", "Count votes for simple choices."), ("Character Map", "Count character frequency."), ("Cache Demo", "Store computed values in a cache dictionary."), ("Duplicate Finder", "Use a set to find duplicates.")],
    9: [("Save Score", "Write a score to a text file."), ("Load Names", "Read names from a file safely."), ("Append Log", "Append events to a log file."), ("Safe Integer", "Handle invalid integer input with try/except."), ("Missing File", "Recover from a missing file."), ("Config Loader", "Read a tiny config file into a dictionary."), ("Report Writer", "Write a simple text report."), ("Safe Menu", "Build a menu app that handles bad input."), ("Note Keeper", "Save and show small notes."), ("CSV Parser", "Parse comma-separated lines without csv module.")],
    10: [("Mini Quiz Game", "Combine functions and loops in a quiz game."), ("Progress Saver", "Save and load game progress."), ("Modular Score App", "Split a score tracker into modules."), ("Utility Module", "Create reusable helpers for a console app."), ("Tracker Menu", "Build a menu-based tracker with storage."), ("Text Report", "Generate a report from collected data."), ("Step Calculator", "Build a calculator that runs multiple steps."), ("Planner App", "Create a tiny console planner."), ("Topic Mixer", "Combine strings, lists, and files in one task."), ("Project Polisher", "Refactor a small multi-step console program.")],
    11: [("Recursive Sum", "Use recursion to sum values."), ("Search Path", "Search data with a clear step-by-step algorithm."), ("Pattern Builder", "Construct a structured algorithmic pattern."), ("Puzzle Solver", "Solve a simple puzzle with repeated decisions."), ("Parser Helper", "Build a reusable parser for text commands."), ("Validation Flow", "Handle a harder sequence of validation rules."), ("Ranking Logic", "Sort and rank results with tie handling."), ("Nested Data", "Work with nested lists or dictionaries."), ("Path Runner", "Choose a path through linked steps."), ("Decompose Problem", "Break a larger task into smaller algorithmic parts.")],
    12: [("Comprehension Refactor", "Turn loops into readable comprehensions."), ("Sequence Generator", "Yield a custom numeric sequence."), ("Timing Decorator", "Wrap a function with a simple timing decorator."), ("Collection Pipeline", "Transform data through several clean steps."), ("Functional Cleanup", "Refactor repetitive code into compact helpers."), ("Helper Toolkit", "Create advanced reusable helper utilities."), ("Data Transformer", "Transform raw records into a cleaner structure."), ("Iterator Logic", "Build a reusable custom iterator."), ("Report Builder", "Generate a compact report from multiple inputs."), ("Readable Refactor", "Improve a messy script while keeping behavior.")],
    13: [("Student Class", "Create a Student class with useful methods."), ("Pet Class", "Model a pet with state changes."), ("Bank Account Lite", "Track balance with a small account class."), ("Quiz Question Class", "Represent a quiz question as an object."), ("State Class", "Store and update simple internal state."), ("Object Practice", "Instantiate several objects and interact with them."), ("Scoreboard Class", "Wrap scoreboard behavior in a class."), ("Inventory Item", "Create an item class for inventory data."), ("Todo Item", "Represent a to-do item with methods."), ("OOP Refactor", "Refactor procedural code into a class.")],
    14: [("Class Team", "Make multiple classes work together."), ("Validation Class", "Validate values inside a class."), ("Composition Demo", "Use one object inside another object."), ("Bug Fix OOP", "Fix bugs inside a class-based program."), ("State Machine", "Model simple state transitions."), ("Organizer App", "Design a small organizer with classes."), ("Cleaner Constructor", "Refactor a constructor for clearer setup."), ("Proc To OOP", "Turn procedural code into OOP design."), ("Aggregator Object", "Collect results through a dedicated object."), ("Service Pattern", "Use a reusable service class for operations.")],
    15: [("Module Project", "Build a mini project across several modules."), ("Advanced Console Flow", "Handle a more complete console application flow."), ("Data Processor", "Process structured data into useful summaries."), ("Result Store", "Persist and reload complex result data."), ("Architecture Cleanup", "Improve module boundaries in a larger script."), ("Debug Project", "Repair an incomplete multi-file project."), ("Terminal Dashboard", "Show a report dashboard in the terminal."), ("Hybrid Engine", "Combine quiz and task logic in one engine."), ("Progress Tracker", "Track student progress across sessions."), ("Capstone Starter", "Finish a capstone-style starter project.")],
}

QUESTION_BANK = {
    1: [
        ("Which function prints text to the terminal?", "Какая функция выводит текст в терминал?", "print()", ["echo()", "show()", "write()"]),
        ("Which function reads a line of input from the student?", "Какая функция читает строку ввода от студента?", "input()", ["read()", "scan()", "ask()"]),
        ("Which line stores the number 7 in variable score?", "Какая строка сохраняет число 7 в переменную score?", "score = 7", ["7 = score", "score == 7", "let score = 7"]),
        ("Which value is a string?", "Какое значение является строкой?", "\"python\"", ["42", "3.14", "True"]),
        ("What does str(9) return?", "Что возвращает str(9)?", "\"9\"", ["9", "9.0", "False"]),
        ("Which line joins name into a greeting?", "Какая строка добавляет name в приветствие?", "\"Hi, \" + name", ["\"Hi\" - name", "\"Hi\" * name", "\"Hi\" / name"]),
        ("Which line asks for a name and saves it?", "Какая строка спрашивает имя и сохраняет его?", "name = input()", ["input(name)", "name == input()", "print(input())"]),
        ("Which value is a whole number?", "Какое значение является целым числом?", "12", ["\"12\"", "12.5", "False"]),
        ("Which line prints the value of age?", "Какая строка выводит значение age?", "print(age)", ["age(print)", "input(age)", "age = print"]),
        ("Which symbol starts a comment in Python?", "Какой символ начинает комментарий в Python?", "#", ["//", "--", "/*"]),
    ],
    2: [
        ("Which operator checks if two values are equal?", "Какой оператор проверяет, равны ли два значения?", "==", ["=", "!=", ":="]),
        ("Which operator means greater than?", "Какой оператор означает больше чем?", ">", ["<", "=", ">="]),
        ("What is the result of 5 > 2?", "Каков результат 5 > 2?", "True", ["False", "5", "2"]),
        ("Which word starts a simple branch in Python?", "Какое слово начинает простую ветку в Python?", "if", ["then", "case", "when"]),
        ("What does 4 % 2 equal?", "Чему равно 4 % 2?", "0", ["2", "1", "4"]),
        ("Which expression checks that age is at least 10?", "Какое выражение проверяет, что age не меньше 10?", "age >= 10", ["age > 10 only", "age = 10", "10 >= age"]),
        ("What is the result of not False?", "Каков результат not False?", "True", ["False", "None", "0"]),
        ("Which expression is True when score is under 50?", "Какое выражение истинно, когда score меньше 50?", "score < 50", ["score > 50", "score == 50", "score <= 0"]),
        ("Which line prints \"pass\" only when mark is 60 or more?", "Какая строка печатает \"pass\" только когда mark не меньше 60?", "if mark >= 60:", ["if mark = 60:", "when mark >= 60:", "pass if mark >= 60"]),
        ("What is the result of True and False?", "Каков результат True and False?", "False", ["True", "None", "0"]),
    ],
    3: [
        ("Which keyword handles the final fallback branch?", "Какое ключевое слово обрабатывает последнюю запасную ветку?", "else", ["elif", "then", "case"]),
        ("Which keyword adds one more condition after if?", "Какое слово добавляет ещё одно условие после if?", "elif", ["else", "next", "switch"]),
        ("Which branch order is correct?", "Какой порядок веток правильный?", "if -> elif -> else", ["if -> else -> elif", "elif -> if -> else", "else -> if -> elif"]),
        ("Which condition checks that age is from 10 to 12 inclusive?", "Какое условие проверяет, что age от 10 до 12 включительно?", "10 <= age <= 12", ["age >= 10 or age <= 12", "age < 10 and age > 12", "age == 10 and 12"]),
        ("Which result should a classifier print for a negative number?", "Какой результат должен печатать классификатор для отрицательного числа?", "\"negative\"", ["\"zero\"", "\"positive\"", "\"string\""]),
        ("Which operator helps check two conditions at the same time?", "Какой оператор помогает проверять два условия одновременно?", "and", ["or", "not", "in"]),
        ("Which branch runs when all previous conditions are false?", "Какая ветка выполняется, когда все предыдущие условия ложны?", "else", ["if", "elif", "try"]),
        ("If weather is 'rain', which message fits best?", "Если погода 'rain', какое сообщение подходит лучше всего?", "\"Take an umbrella\"", ["\"Wear sunglasses\"", "\"Open a file\"", "\"Sort a list\""]),
        ("Which branch can be used to set a teen ticket price?", "Какая ветка может использоваться для цены билета для подростка?", "elif 13 <= age <= 17:", ["while 13 <= age <= 17:", "for age in 13 <= 17:", "def teen(age):"]),
        ("Which line is best for a weekday/weekend classifier?", "Какая строка лучше подходит для классификатора weekday/weekend?", "if day in weekdays:", ["if day = weekdays:", "weekdays if day:", "for day == weekdays:"]),
    ],
    4: [
        ("Which keyword starts a counted loop?", "Какое слово начинает цикл со счётчиком?", "for", ["repeat", "loop", "count"]),
        ("Which function is often used with for to repeat N times?", "Какая функция часто используется с for, чтобы повторить N раз?", "range()", ["count()", "times()", "repeat()"]),
        ("Which keyword starts a loop that can run until a condition changes?", "Какое слово начинает цикл, который может работать, пока не изменится условие?", "while", ["if", "elif", "case"]),
        ("What does range(3) produce for a loop?", "Что даёт range(3) для цикла?", "0, 1, 2", ["1, 2, 3", "0, 1, 2, 3", "3 only"]),
        ("Which line adds number to total inside a loop?", "Какая строка добавляет number к total внутри цикла?", "total += number", ["total =+ number", "total == number", "number += total"]),
        ("Which statement stops a loop early?", "Какой оператор останавливает цикл раньше времени?", "break", ["skip", "stop", "pass"]),
        ("Which statement jumps to the next loop step?", "Какой оператор переходит к следующему шагу цикла?", "continue", ["next", "break", "redo"]),
        ("Which loop is best for asking until the answer is correct?", "Какой цикл лучше для вопроса, пока ответ не станет правильным?", "while", ["if", "def", "class"]),
        ("Which line prints stars 5 times?", "Какая строка печатает звёздочку 5 раз?", "for _ in range(5):", ["while range(5):", "if _ in range(5):", "repeat 5 times:"]),
        ("What should a countdown from 3 print first?", "Что должно напечататься первым в обратном отсчёте от 3?", "3", ["0", "1", "2"]),
    ],
    5: [
        ("Which method makes all letters lowercase?", "Какой метод переводит все буквы в нижний регистр?", "lower()", ["small()", "down()", "casefolds()"]),
        ("Which slice gets the first three letters of word?", "Какой срез берёт первые три буквы word?", "word[:3]", ["word[3:]", "word[1:3]", "word[-3:]"]),
        ("Which slice reverses a string?", "Какой срез переворачивает строку?", "text[::-1]", ["text[::1]", "text[:1]", "text[-1]"]),
        ("Which method removes spaces from the start and end?", "Какой метод убирает пробелы в начале и конце?", "strip()", ["trim()", "clean()", "cut()"]),
        ("Which method splits a sentence into words?", "Какой метод делит предложение на слова?", "split()", ["divide()", "cut()", "chunk()"]),
        ("Which method joins a list of words with spaces?", "Какой метод соединяет список слов пробелами?", "\" \".join(words)", ["words.join(\" \")", "join(words)", "\" \"+words"]),
        ("Which method replaces one letter with another?", "Какой метод заменяет одну букву на другую?", "replace()", ["swap()", "change()", "rewrite()"]),
        ("Which expression gets the last character of name?", "Какое выражение получает последний символ name?", "name[-1]", ["name[1]", "name[last]", "last(name)"]),
        ("Which expression checks if cleaned text is a palindrome?", "Какое выражение проверяет, что очищенный текст палиндром?", "text == text[::-1]", ["text = text[::-1]", "text > text[::-1]", "reverse(text)"]),
        ("Which function gives the length of a word?", "Какая функция возвращает длину слова?", "len()", ["size()", "count()", "measure()"]),
    ],
    6: [
        ("Which type stores an ordered collection of values?", "Какой тип хранит упорядоченную коллекцию значений?", "list", ["dict", "set", "int"]),
        ("Which expression gets the first item in items?", "Какое выражение получает первый элемент items?", "items[0]", ["items[1]", "items[-1]", "first(items)"]),
        ("Which method adds a new value to the end of a list?", "Какой метод добавляет новое значение в конец списка?", "append()", ["add()", "push()", "insert_end()"]),
        ("Which built-in function returns the largest number in a list?", "Какая встроенная функция возвращает наибольшее число в списке?", "max()", ["high()", "top()", "largest()"]),
        ("Which built-in function returns the smallest number in a list?", "Какая встроенная функция возвращает наименьшее число в списке?", "min()", ["low()", "smallest()", "bottom()"]),
        ("Which loop is common for visiting every list item?", "Какой цикл обычно используют, чтобы пройти по каждому элементу списка?", "for item in items:", ["while item in items:", "if item in items:", "visit items:"]),
        ("Which method sorts a list in place?", "Какой метод сортирует список на месте?", "sort()", ["sorted()", "arrange()", "order()"]),
        ("Which expression combines two lists?", "Какое выражение объединяет два списка?", "list_a + list_b", ["list_a - list_b", "list_a / list_b", "merge(list_a list_b)"]),
        ("Which method finds the index of a value?", "Какой метод находит индекс значения?", "index()", ["find()", "search()", "position()"]),
        ("Which line can help remove duplicates while keeping only unique values?", "Какая строка может помочь убрать дубликаты и оставить только уникальные значения?", "list(set(items))", ["set(list(items)", "unique(items) only", "items.remove_duplicates()"]),
    ],
    7: [
        ("Which keyword defines a function?", "Какое слово определяет функцию?", "def", ["func", "make", "lambda"]),
        ("Where does a function send a result back?", "Чем функция возвращает результат обратно?", "return", ["print", "give", "send"]),
        ("What is the name inside def greet(name): called?", "Как называется name внутри def greet(name):?", "parameter", ["loop", "module", "index"]),
        ("What is greet(\"Ada\") using inside a call?", "Что используется в greet(\"Ada\") внутри вызова?", "argument", ["parameter", "comment", "return"]),
        ("Which function is reusable?", "Какая функция считается переиспользуемой?", "A function with a clear single job", ["A function with 100 unrelated lines", "A function that only works once", "A function with no name"]),
        ("Which helper is best for checking that age is positive?", "Какой helper лучше подходит для проверки, что age положительный?", "def is_positive(age):", ["for is_positive(age):", "class is_positive(age):", "if is_positive(age):"]),
        ("Which result should return be inside a function?", "Где должен находиться return в функции?", "Inside the function block", ["Outside every function", "Only in comments", "Inside import"]),
        ("Which design is cleaner?", "Какой дизайн чище?", "Several small helper functions", ["One giant function for everything", "No functions at all", "Only comments with no code"]),
        ("Which function header takes two numbers?", "Какой заголовок функции принимает два числа?", "def add(a, b):", ["def add[a, b]:", "function add(a, b)", "add(a, b):"]),
        ("What should a greeting function usually return?", "Что обычно должна возвращать функция приветствия?", "A greeting string", ["A random file", "A loop keyword", "A class name"]),
    ],
    8: [
        ("Which type stores key and value pairs?", "Какой тип хранит пары ключ-значение?", "dict", ["list", "tuple", "float"]),
        ("Which line gets the value for key 'name' from student?", "Какая строка получает значение по ключу 'name' из student?", "student['name']", ["student('name')", "student.name()", "student.name['name']"]),
        ("Which method safely gets a value from a dictionary?", "Какой метод безопасно получает значение из словаря?", "get()", ["take()", "fetch()", "value()"]),
        ("Which type keeps only unique items?", "Какой тип хранит только уникальные элементы?", "set", ["list", "dict", "str"]),
        ("Which line can count votes in a dictionary?", "Какая строка может считать голоса в словаре?", "votes[name] = votes.get(name, 0) + 1", ["votes[name] += name", "votes = name + 1", "name.get(votes)"]),
        ("Which loop is common for dictionary key and value pairs?", "Какой цикл часто используют для пар ключ-значение словаря?", "for key, value in data.items():", ["for key in value.items():", "while data.items():", "for items in data:"]),
        ("Which method adds one item to a set?", "Какой метод добавляет один элемент в set?", "add()", ["append()", "push()", "extend()"]),
        ("Which structure is best for word frequency counting?", "Какая структура лучше всего подходит для подсчёта частоты слов?", "dictionary", ["float", "tuple", "boolean"]),
        ("Which expression checks if name is already in seen?", "Какое выражение проверяет, есть ли name уже в seen?", "name in seen", ["name == seen", "name = seen", "seen(name)"]),
        ("Which method returns dictionary pairs for a report loop?", "Какой метод возвращает пары словаря для цикла отчёта?", "items()", ["pairs()", "values()", "keysvalues()"]),
    ],
    9: [
        ("Which function opens a file?", "Какая функция открывает файл?", "open()", ["read()", "file()", "load()"]),
        ("Which mode is used to write a new text file?", "Какой режим используется для записи нового текстового файла?", "\"w\"", ["\"r\"", "\"a\"", "\"x\" only for reading"]),
        ("Which mode appends new text to the end of a file?", "Какой режим добавляет новый текст в конец файла?", "\"a\"", ["\"r\"", "\"w\"", "\"q\""]),
        ("Which keyword makes file handling cleaner and safer?", "Какое слово делает работу с файлами чище и безопаснее?", "with", ["use", "safe", "guard"]),
        ("Which block catches a ValueError from bad integer input?", "Какой блок ловит ValueError от плохого ввода целого числа?", "except ValueError:", ["catch ValueError:", "error ValueError:", "rescue ValueError:"]),
        ("Which function turns text into an integer?", "Какая функция превращает текст в целое число?", "int()", ["str()", "float()", "number()"]),
        ("Which exception may happen when a file is missing?", "Какое исключение может возникнуть, если файл отсутствует?", "FileNotFoundError", ["MissingFile", "PathError", "LookupError always"]),
        ("Which method reads all lines from a file into a list?", "Какой метод читает все строки файла в список?", "readlines()", ["readlist()", "lines()", "splitlines() file mode"]),
        ("Which line writes one text line to report?", "Какая строка записывает одну текстовую строку в report?", "report.write(line)", ["report.print(line)", "write(report, line)", "line.write(report)"]),
        ("Which structure is useful around risky code?", "Какая структура полезна вокруг рискованного кода?", "try/except", ["if/elif only", "for/else", "class/import"]),
    ],
    10: [
        ("Which file usually stores shared helper functions?", "Какой файл обычно хранит общие вспомогательные функции?", "utils.py", ["helpers.txt", "notes.md", "run.exe"]),
        ("Which statement imports add from helpers.py?", "Какая строка импортирует add из helpers.py?", "from helpers import add", ["import add from helpers", "helpers.add import", "include helpers.add"]),
        ("Which design is better for a menu app?", "Какой дизайн лучше для menu app?", "Separate input, logic, and storage functions", ["One huge block with everything mixed", "No functions", "Only comments"]),
        ("Which file format is easy for a simple text report?", "Какой формат файла удобен для простого текстового отчёта?", ".txt", [".png", ".mp3", ".exe"]),
        ("Which function is good for a reusable main menu?", "Какая функция подходит для переиспользуемого главного меню?", "show_menu()", ["menu.txt", "open_menu_file()", "mainloopclass()"]),
        ("What should happen after loading saved progress?", "Что должно происходить после загрузки сохранённого прогресса?", "The program continues with the loaded data", ["The program deletes the file", "The program exits immediately always", "The imports stop working"]),
        ("Which module line is valid Python?", "Какая строка модуля является корректным Python?", "import json", ["module json", "using json", "include json"]),
        ("Which kind of app combines files, functions, and decisions?", "Какой вид приложения объединяет файлы, функции и ветвления?", "A small console project", ["A plain variable only", "A single comment", "A browser tab only"]),
        ("Which function should usually call the full program flow?", "Какая функция обычно запускает полный поток программы?", "main()", ["start.py", "flow()", "entry.txt"]),
        ("Which goal fits Level 10 best?", "Какая цель лучше всего подходит для уровня 10?", "Combine earlier topics into one small program", ["Memorize one keyword only", "Avoid files forever", "Use classes for everything immediately"]),
    ],
    11: [
        ("What is recursion?", "Что такое рекурсия?", "A function calling itself on a smaller case", ["A loop with no condition", "A file opening itself", "A variable with two names"]),
        ("Why does recursion need a base case?", "Почему рекурсии нужен базовый случай?", "To stop the calls", ["To import modules", "To sort a list automatically", "To print colors"]),
        ("Which list index is often used in a simple recursive head/tail split?", "Какой индекс часто используют в простом рекурсивном разбиении на голову и хвост?", "0", ["-2", "2", "10"]),
        ("Which strategy helps solve a puzzle step by step?", "Какая стратегия помогает решать задачу шаг за шагом?", "Break it into smaller subproblems", ["Guess randomly forever", "Delete the input", "Use one giant print"]),
        ("Which algorithmic task often needs comparisons inside a loop?", "Какая алгоритмическая задача часто требует сравнений внутри цикла?", "Finding the best score", ["Importing rich", "Writing comments only", "Changing font size"]),
        ("What does a parser usually do?", "Что обычно делает parser?", "Turns raw text into structured pieces", ["Draws a panel", "Encrypts a monitor", "Creates random names"]),
        ("Which structure is useful for ranking students by score?", "Какая структура полезна для ранжирования студентов по баллам?", "A sorted list of records", ["A single integer only", "A boolean only", "A comment block"]),
        ("Which idea helps when handling nested data?", "Какая идея помогает при работе со вложенными данными?", "Process one layer at a time", ["Ignore structure completely", "Flatten everything by magic", "Use print only"]),
        ("Which question is important in path logic?", "Какой вопрос важен в path logic?", "What happens at each next step?", ["What color is the terminal?", "How tall is the file?", "Which keyboard is used?"]),
        ("Which habit improves algorithmic problem solving?", "Какая привычка улучшает алгоритмическое мышление?", "Write a small plan before coding", ["Start with random code", "Avoid testing", "Rename everything every minute"]),
    ],
    12: [
        ("Which expression is a list comprehension?", "Какое выражение является list comprehension?", "[x * 2 for x in nums]", ["for x in nums: x * 2", "list(x*2)", "(x * 2)"]),
        ("Which keyword is used inside a generator function to produce values?", "Какое слово используют внутри generator function для выдачи значений?", "yield", ["return only", "send", "emit"]),
        ("What is a decorator used for?", "Для чего используют decorator?", "To wrap and extend function behavior", ["To delete functions", "To sort files only", "To rename variables automatically"]),
        ("Which expression filters even numbers in a comprehension?", "Какое выражение фильтрует чётные числа в comprehension?", "[x for x in nums if x % 2 == 0]", ["[if x % 2 == 0 for x in nums]", "[x if nums]", "[x / 2 for x in nums]"]),
        ("What does next(gen) do?", "Что делает next(gen)?", "Gets the next yielded value", ["Sorts the generator", "Stops Python", "Imports the generator"]),
        ("Which decorator header is valid?", "Какой заголовок decorator является корректным?", "@timer", ["#timer", "decorator timer", "timer@"]),
        ("Which goal fits a clean data pipeline?", "Какая цель подходит для чистого data pipeline?", "Transform data through small readable steps", ["Put everything in one line no matter what", "Never reuse code", "Avoid functions"]),
        ("Which tool is good for lazy sequences?", "Какой инструмент хорош для ленивых последовательностей?", "generator", ["float", "comment", "panel"]),
        ("Which refactor is cleaner?", "Какой рефакторинг чище?", "Replace repeated loops with one helper", ["Copy the same loop 5 times", "Hide logic in comments", "Rename nothing and hope"]),
        ("Which style matters most at this level?", "Какой стиль важнее всего на этом уровне?", "Compact but readable code", ["Shortest code even if unclear", "No names for variables", "Everything in one print"]),
    ],
    13: [
        ("Which keyword starts a class definition?", "Какое слово начинает определение класса?", "class", ["object", "type", "def"]),
        ("Which method usually creates object state first?", "Какой метод обычно первым создаёт состояние объекта?", "__init__", ["__start__", "__make__", "__create__"]),
        ("What is self inside a method?", "Что такое self внутри метода?", "The current object", ["A random module", "A global variable only", "A file path"]),
        ("Which line creates a Student object?", "Какая строка создаёт объект Student?", "student = Student()", ["student = class Student()", "Student = student()", "create Student()"]),
        ("Where should an object's data usually live?", "Где обычно должны храниться данные объекта?", "In attributes on self", ["Only in print()", "Only in comments", "Only in import lines"]),
        ("Which method name sounds good for changing a pet mood?", "Какое имя метода хорошо подходит для изменения настроения pet?", "pet.play()", ["pet = play()", "play.pet()", "pet:play"]),
        ("What is encapsulated state?", "Что такое encapsulated state?", "Data stored and managed by an object", ["A set of comments", "A broken import", "A random loop"]),
        ("Which design is better for a scoreboard class?", "Какой дизайн лучше для класса scoreboard?", "Methods like add_score and show_table", ["Only one giant global list", "No methods at all", "A file with no class"]),
        ("What does an instance mean?", "Что означает instance?", "One object made from a class", ["A class inside a loop", "A variable name only", "A comment style"]),
        ("Why use classes at this level?", "Зачем использовать классы на этом уровне?", "To group data and behavior together", ["To avoid functions forever", "To remove variables", "To make every program longer"]),
    ],
    14: [
        ("What is composition in OOP?", "Что такое composition в ООП?", "One object storing another useful object", ["A loop inside a function", "A comment inside a class", "A file inside a string"]),
        ("Where should validation often happen?", "Где часто должна происходить валидация?", "Close to where the data is set", ["Only at program exit", "Only in README", "Never"]),
        ("Which constructor is cleaner?", "Какой конструктор чище?", "A constructor with clear fields and checks", ["A constructor with 20 unrelated side effects", "A constructor with random prints only", "No constructor ever"]),
        ("Which class setup shows composition?", "Какой вариант показывает composition?", "Library has a list of Book objects", ["Library = Book + int", "Book inherits from every class", "Library is only a string"]),
        ("What is a state transition?", "Что такое state transition?", "A controlled move from one object state to another", ["A random import", "A file rename", "A comment block"]),
        ("Which refactor improves OOP design?", "Какой рефакторинг улучшает ООП-дизайн?", "Move repeated logic into methods", ["Copy logic into three classes", "Delete method names", "Put all code in __init__"]),
        ("Which service class sounds reasonable?", "Какой service class звучит разумно?", "ResultCalculator", ["EverythingManagerForever", "DoAllNow", "ClassClass"]),
        ("Which bug is common in class code?", "Какая ошибка часто встречается в коде классов?", "Forgetting self on a method parameter", ["Using a variable name", "Importing pathlib", "Writing docstrings"]),
        ("What should an aggregator object do?", "Что должен делать aggregator object?", "Collect and summarize results", ["Open browsers", "Change Python version", "Delete tasks"]),
        ("Which OOP goal fits this level?", "Какая цель ООП подходит этому уровню?", "Several classes working together clearly", ["One class for every single line", "No validation at all", "Avoid state completely"]),
    ],
    15: [
        ("Which layout is best for a small multi-file project?", "Какая структура лучше для небольшого проекта из нескольких файлов?", "Separate modules by responsibility", ["Put every file in one mega file", "Use random names", "Store code in README only"]),
        ("Which module would fit result persistence?", "Какой модуль подходит для сохранения результатов?", "storage.py", ["colors.py only", "banner.txt", "screen.jpg"]),
        ("What does architecture cleanup usually improve?", "Что обычно улучшает очистка архитектуры?", "Clearer boundaries between parts of the app", ["More duplicate code", "More global variables", "Less testing"]),
        ("Which design helps a progress tracker?", "Какой дизайн помогает progress tracker?", "A model plus storage plus reporting flow", ["One print statement", "One global string", "One empty class"]),
        ("What should a reporting dashboard focus on?", "На чём должен фокусироваться reporting dashboard?", "Useful summaries and readable structure", ["Random colors only", "Huge paragraphs only", "Deleting old data first"]),
        ("Which module is a good home for business logic?", "Какой модуль хорошо подходит для бизнес-логики?", "engine.py", ["logo.png", "requirements.txt", "notes.md"]),
        ("Which practice fits debugging an incomplete project?", "Какая практика подходит для отладки незавершённого проекта?", "Test one failing part at a time", ["Rewrite everything immediately", "Ignore errors", "Rename all files first"]),
        ("Which data format is useful for saved structured results?", "Какой формат данных полезен для сохранённых структурированных результатов?", "JSON", ["MP3", "PNG", "GIF"]),
        ("What is a capstone-style task?", "Что такое задание capstone-style?", "A larger task that combines many earlier skills", ["A task with only one print", "A task with no code", "A task about keyboard color"]),
        ("Which student skill matters most at this super level?", "Какой навык студента важнее всего на этом суперуровне?", "Independent problem solving with clean structure", ["Choosing random answers", "Copying without reading", "Avoiding tests"]),
    ],
}


def build_questions(language: str) -> list[dict[str, object]]:
    questions: list[dict[str, object]] = []
    for level, question_rows in QUESTION_BANK.items():
        for index, (prompt_en, prompt_ru, answer, distractors) in enumerate(question_rows, start=1):
            prompt = prompt_en if language == "en" else prompt_ru
            questions.append(
                {
                    "id": f"{language}-L{level:02d}-Q{index:02d}",
                    "level": level,
                    "language": language,
                    "type": "multiple_choice",
                    "prompt": prompt,
                    "options": [answer, *distractors],
                    "correct_answer": answer,
                    "hint": None,
                    "tags": [f"level_{level:02d}", "python"],
                    "explanation": f"Teacher note for level {level} question {index}.",
                }
            )
    return questions


SCENARIOS_EN = [
    "Imagine this task is part of a small school coding club demo.",
    "Treat this task like a tiny tool for a student notebook.",
    "Build this task as if it will be shown at a classroom mini-project day.",
    "Pretend this task helps a student solve a real everyday problem.",
    "Think of this task as a console feature for a fun study app.",
    "Build a neat version that another student could understand quickly.",
    "Pretend a teacher will test this with two or three different examples.",
    "Make the result easy to read for someone checking it in the terminal.",
    "Treat this as a small feature inside a larger practice project.",
    "Build it so a student can clearly compare the output with the example.",
]

SCENARIOS_RU = [
    "Представь, что это задание входит в маленькую демонстрацию для школьного кружка.",
    "Отнесись к задаче как к маленькому инструменту для учебной тетради.",
    "Сделай задачу так, будто её покажут на мини-дне проектов в классе.",
    "Представь, что задача помогает студенту решить обычную повседневную проблему.",
    "Считай, что это маленькая функция для весёлого учебного консольного приложения.",
    "Сделай аккуратную версию, которую другой студент поймёт быстро.",
    "Представь, что преподаватель проверит это на двух или трёх разных примерах.",
    "Сделай результат удобным для чтения в терминале.",
    "Считай, что это часть более крупного тренировочного проекта.",
    "Сделай так, чтобы студент мог легко сравнить вывод с примером.",
]


def rough_translate_description(description: str) -> str:
    translated = description
    replacements = {
        "Print ": "Выведи ",
        "Read ": "Прочитай ",
        "Compare ": "Сравни ",
        "Turn ": "Преобразуй ",
        "Format ": "Отформатируй ",
        "Show ": "Покажи ",
        "Repeat ": "Повтори ",
        "Display ": "Покажи ",
        "Report ": "Сообщи ",
        "Decide ": "Определи ",
        "Choose ": "Выбери ",
        "Check ": "Проверь ",
        "React ": "Среагируй ",
        "Give ": "Дай ",
        "Set ": "Определи ",
        "Classify ": "Классифицируй ",
        "Accept ": "Принимай ",
        "Use ": "Используй ",
        "Add ": "Добавь ",
        "Draw ": "Нарисуй ",
        "Track ": "Отслеживай ",
        "Count ": "Посчитай ",
        "Reverse ": "Разверни ",
        "Reduce ": "Уменьши ",
        "Replace ": "Замени ",
        "Split ": "Раздели ",
        "Convert ": "Преобразуй ",
        "Hide ": "Скрой ",
        "Calculate ": "Вычисли ",
        "Build ": "Построй ",
        "Store ": "Сохрани ",
        "Look up ": "Найди ",
        "Write ": "Запиши ",
        "Handle ": "Обработай ",
        "Create ": "Создай ",
        "Combine ": "Объедини ",
        "Improve ": "Улучши ",
        "Finish ": "Заверши ",
        "a greeting": "приветствие",
        "the student's name": "имя студента",
        "a friendly sentence": "дружелюбную фразу",
        "their total": "их сумму",
        "input text into a number": "текстовый ввод в число",
        "a sentence": "предложение",
        "an age value": "значение возраста",
        "a favourite animal card": "карточку про любимое животное",
        "a temperature message": "сообщение о температуре",
        "a small arithmetic expression": "результат небольшого выражения",
        "two numbers and print the larger one": "два числа и выведи большее",
        "a score is enough to pass": "хватает ли балла для прохождения",
        "if a number is even or odd": "является ли число чётным или нечётным",
        "a relation between two values": "отношение между двумя значениями",
        "an operation with if statements": "операцию с помощью if",
        "a yes or no answer safely": "ответ yes/no безопасно",
        "if age is inside a valid range": "попадает ли возраст в допустимый диапазон",
        "different feedback for score bands": "разные сообщения для диапазонов баллов",
        "two text values for equality": "два текстовых значения на равенство",
        "to red, yellow, or green": "на красный, жёлтый или зелёный",
    }
    for source, target in replacements.items():
        translated = translated.replace(source, target)
    return translated


def sample_case(level: int, task_number: int, title: str) -> tuple[str, str]:
    lowered = title.lower()
    if "greeting" in lowered or "name" in lowered:
        return "Mila", "Hello, Mila!"
    if "sum" in lowered or "calculator" in lowered or "math" in lowered:
        return "7\n5", "Result: 12"
    if "compare" in lowered or "bigger" in lowered:
        return "8\n3", "Bigger number: 8"
    if "age" in lowered or "ticket" in lowered:
        return "12", "Message: Student ticket"
    if "traffic" in lowered:
        return "green", "Go"
    if "count" in lowered or "countdown" in lowered:
        return "5", "1\n2\n3\n4\n5"
    if "pattern" in lowered or "star" in lowered:
        return "3", "*\n**\n***"
    if "vowel" in lowered:
        return "banana", "Vowel count: 3"
    if "reverse" in lowered:
        return "python", "nohtyp"
    if "palindrome" in lowered:
        return "level", "Palindrome: yes"
    if "word frequency" in lowered or "letter counter" in lowered or "character map" in lowered:
        return "cat cat dog", "cat: 2\ndog: 1"
    if "phone" in lowered:
        return "Mila", "Found: Mila -> 555-0101"
    if "save" in lowered or "load" in lowered or "report" in lowered or "note" in lowered:
        return "", "Done: file updated"
    if "student class" in lowered:
        return "", "Student: Mila | Score: 95"
    if "pet class" in lowered:
        return "", "Pet: Luna | Mood: happy"
    if "bank account" in lowered:
        return "", "Balance: 120"
    if "dashboard" in lowered:
        return "", "Students: 3\nAverage score: 88"
    if "tracker" in lowered or "progress" in lowered:
        return "", "Progress saved successfully"
    if level >= 13:
        return "", "Result: object created and processed"
    if level >= 9:
        return "", "Done successfully"
    return "sample input", "Result: sample output"


def task_readme(level: int, task_number: int, title: str, description: str) -> str:
    level_label = f"Super Level {level:02d}" if level >= 13 else f"Level {level:02d}"
    sample_input, sample_output = sample_case(level, task_number, title)
    return f"""# {title}

## Goal
{description}

## Scenario
{SCENARIOS_EN[(task_number - 1) % len(SCENARIOS_EN)]}

## What the program should do
- read input from the student when needed;
- complete every TODO section in `starter.py`;
- keep the code readable and split the work into small clear steps;
- print clear output in the terminal;
- make the final output easy to compare with the sample below.

## Suggested Work Plan
1. Read the task title and decide what data the program needs.
2. Write the missing code in the TODO blocks.
3. Run the file and compare your result with the sample output.
4. Test at least one extra example of your own.

## What Success Looks Like
- the script runs without crashing;
- the output matches the task goal;
- the result is close in format to the sample output;
- variable names and printed messages are easy to read;
- the solution uses ideas from {level_label}.

## Example Input
```text
{sample_input}
```

## Example Output
```text
{sample_output}
```

## Student Check
If your final output tells the same story as the sample output and the program works for one more test case, the task is probably solved correctly.
"""


def task_readme_ru(level: int, task_number: int, title: str, description: str) -> str:
    level_label = f"Суперуровень {level:02d}" if level >= 13 else f"Уровень {level:02d}"
    sample_input, sample_output = sample_case(level, task_number, title)
    return f"""# {title}

## Цель
Сделай программу по теме «{title}».
Краткая оригинальная формулировка: {description}

## Сюжет
{SCENARIOS_RU[(task_number - 1) % len(SCENARIOS_RU)]}

## Что должна делать программа
- при необходимости читать данные от студента;
- дописать все блоки TODO в `starter.py`;
- держать код понятным и аккуратным;
- печатать результат так, чтобы его было легко сравнить с примером ниже.

## Как лучше выполнять задачу
1. Сначала пойми, какие данные нужны программе.
2. Заполни TODO по шагам, а не всё сразу.
3. Запусти файл и сравни результат с примером вывода.
4. Проверь ещё хотя бы один свой пример.

## Признаки хорошего решения
- скрипт запускается без ошибки;
- вывод соответствует цели задачи;
- формат вывода похож на пример;
- имена переменных и сообщения понятные;
- решение использует идеи из темы {level_label}.

## Пример ввода
```text
{sample_input}
```

## Пример вывода
```text
{sample_output}
```

## Самопроверка студента
Если итоговый вывод передаёт ту же идею, что и пример, и программа проходит ещё один твой тест, то задача, скорее всего, решена правильно.
"""


def starter_code(level: int, task_number: int, title: str) -> str:
    level_label = f"Super Level {level:02d}" if level >= 13 else f"Level {level:02d}"
    sample_input, sample_output = sample_case(level, task_number, title)
    if level <= 6:
        return f'''"""{level_label} Task {task_number:02d}: {title}."""


def main() -> None:
    print("Task: {title}")

    # TODO 1:
    # Read the input values you need for this task.
    # If the task needs more than one value, ask for them one by one.

    # TODO 2:
    # Convert the input to the correct type.
    # Example: use int(...) for numbers when needed.

    # TODO 3:
    # Write the main logic here.
    # Use the topic of {level_label} to build the answer step by step.

    # TODO 4:
    # Print the final result in a clean format.
    # Compare it with the sample from README.md or README.ru.md.
    print("Expected sample output idea:")
    print("""{sample_output}""")


if __name__ == "__main__":
    main()
'''
    if level <= 12:
        return f'''"""{level_label} Task {task_number:02d}: {title}."""


def read_data() -> dict[str, str]:
    """Read the values needed for the task."""
    # TODO 1:
    # Ask the student for the required values.
    # Return them in a dictionary so the next step can use them.
    return {{}}


def solve(data: dict[str, str]) -> str:
    """Turn the raw input data into the final answer."""
    # TODO 2:
    # Convert text values to numbers or collections if needed.

    # TODO 3:
    # Implement the main logic for "{title}" here.
    # Prefer small clear steps over one huge expression.
    return "Replace this text with the real result."


def show_result(result: str) -> None:
    """Print the result in the final user-facing format."""
    # TODO 4:
    # Adjust the printed format so it matches the README example closely.
    print(result)


def main() -> None:
    print("Task: {title}")
    data = read_data()
    result = solve(data)
    show_result(result)


if __name__ == "__main__":
    main()
'''
    return f'''"""{level_label} Task {task_number:02d}: {title}."""


class TaskModel:
    """Placeholder model for the main object in this task."""

    def __init__(self) -> None:
        # TODO 1:
        # Add the fields that this object needs to store.
        pass

    def process(self) -> str:
        # TODO 2:
        # Implement the main behavior of the object here.
        return "Replace this text with the real result."


def build_demo_object() -> TaskModel:
    # TODO 3:
    # Create and configure the object with useful sample data or user input.
    return TaskModel()


def main() -> None:
    print("Task: {title}")
    model = build_demo_object()

    # TODO 4:
    # If the task needs several objects working together,
    # create them here and connect them clearly.

    result = model.process()

    # TODO 5:
    # Format the final text so the student can compare it
    # with the README sample output.
    print(result)


if __name__ == "__main__":
    main()
'''


def solution_note(level: int, title: str) -> str:
    level_label = f"Super Level {level:02d}" if level >= 13 else f"Level {level:02d}"
    return f"# {title}\n\nUse this task to practice {level_label} ideas. Encourage the student to plan, code, and test with at least two examples.\n"


def build_raw_questions() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for language in ("en", "ru"):
        path = RAW_DIR / f"{language}_questions.json"
        payload = build_questions(language)
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def build_levels() -> None:
    for level, task_list in LEVEL_TASKS.items():
        level_dir = LEVELS_DIR / f"level_{level:02d}"
        tasks_dir = level_dir / "tasks"
        tasks_dir.mkdir(parents=True, exist_ok=True)
        title = f"Super Level {level:02d}" if level >= 13 else f"Level {level:02d}"
        (level_dir / "overview.md").write_text(
            f"# {title}\n\nThis level focuses on {LEVEL_TOPICS[level]}.\n",
            encoding="utf-8",
        )
        manifest = []
        for task_number, (task_title, description) in enumerate(task_list, start=1):
            task_dir = tasks_dir / f"task_{task_number:02d}"
            task_dir.mkdir(parents=True, exist_ok=True)
            sample_input, sample_output = sample_case(level, task_number, task_title)
            (task_dir / "README.md").write_text(task_readme(level, task_number, task_title, description), encoding="utf-8")
            (task_dir / "README.ru.md").write_text(task_readme_ru(level, task_number, task_title, description), encoding="utf-8")
            (task_dir / "starter.py").write_text(starter_code(level, task_number, task_title), encoding="utf-8")
            (task_dir / "example_output.txt").write_text(sample_output + "\n", encoding="utf-8")
            manifest.append(
                {
                    "level": level,
                    "task_id": f"task_{task_number:02d}",
                    "title": task_title,
                    "description": description,
                    "relative_path": f"levels/level_{level:02d}/tasks/task_{task_number:02d}",
                }
            )
        (level_dir / "tasks_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def build_teacher_materials() -> None:
    solutions_dir = TEACHER_DIR / "solutions"
    notes_dir = TEACHER_DIR / "notes"
    solutions_dir.mkdir(parents=True, exist_ok=True)
    notes_dir.mkdir(parents=True, exist_ok=True)
    for level, task_list in LEVEL_TASKS.items():
        level_solution_dir = solutions_dir / f"level_{level:02d}"
        level_solution_dir.mkdir(parents=True, exist_ok=True)
        title = f"Super Level {level:02d}" if level >= 13 else f"Level {level:02d}"
        (notes_dir / f"level_{level:02d}.md").write_text(
            f"# {title} teacher notes\n\nFocus: {LEVEL_TOPICS[level]}.\n",
            encoding="utf-8",
        )
        for task_number, (task_title, _) in enumerate(task_list, start=1):
            (level_solution_dir / f"task_{task_number:02d}.md").write_text(
                solution_note(level, task_title),
                encoding="utf-8",
            )


def main() -> None:
    build_raw_questions()
    build_levels()
    build_teacher_materials()


if __name__ == "__main__":
    main()
