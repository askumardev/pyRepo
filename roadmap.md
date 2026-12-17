# Python Learning Roadmap

A practical roadmap to learn Python from fundamentals to advanced application development. Study each section in order, write code every day, and complete the practice projects before moving to the next phase.

## 1. Setup and Development Tools

### Concepts

- Install Python and verify the interpreter
- Understand `python`, `python3`, and virtual environments
- Use VS Code, Thonny, or PyCharm
- Run scripts from the terminal
- Read and use traceback messages
- Learn basic terminal commands
- Use `pip` to install packages
- Create `requirements.txt` or `pyproject.toml`

### Practice

- Run `python3 --version`
- Create and activate a virtual environment
- Install a package and import it in a script
- Debug a small program using breakpoints

### Run command

```bash
python3 filename.py
```

## 2. Python Basics

### Concepts

- Comments and documentation
- Variables and constants
- Input and output
- `print()` and formatted strings
- Naming conventions
- Keywords and built-in functions
- Python statements and indentation
- Operators:
  - Arithmetic
  - Assignment
  - Comparison
  - Logical
  - Identity
  - Membership
  - Bitwise
- Type conversion
- Escape sequences
- Understanding `int`, `float`, `bool`, `str`, `bytes`, and `None`

### Practice

- Build a calculator
- Convert units
- Validate user input
- Format names and currency
- Create a number guessing game

## 3. Control Flow

### Concepts

- `if`, `elif`, and `else`
- Nested conditions
- Ternary expressions
- `while` loops
- `for` loops
- `range()`
- `break`, `continue`, and `pass`
- Loop `else`
- Match/case statements
- Avoiding infinite loops

### Practice

- Display multiplication tables
- Count odd and even numbers
- Print number patterns
- Create a menu-based console application
- Implement a login attempt limit

## 4. Strings

### Concepts

- Creating strings
- String indexing and slicing
- Immutability
- String concatenation and repetition
- `split()` and `join()`
- `strip()`, `lower()`, `upper()`
- `replace()`, `find()`, and `count()`
- `startswith()` and `endswith()`
- String formatting: `f-string`, `format()`, `%`
- Escape characters
- Raw strings
- Regular expressions

### Practice

- Validate an email address
- Count words and characters
- Reverse words in a sentence
- Clean and normalize user input
- Extract patterns using regex

### Existing examples

- [Basics/str](Basics/str)
- [cop/email_regex.py](cop/email_regex.py)
- [cop/mobile_no_regex.py](cop/mobile_no_regex.py)

## 5. Arrays, Lists, Tuples, and Sets

### Lists

- Creation and indexing
- Slicing
- Adding and removing elements
- Iteration
- Copying and aliasing
- List comprehension
- Nested lists
- Sorting and searching
- Common list methods

### Tuples

- Creation and immutability
- Tuple unpacking
- Named tuples
- Tuples as dictionary keys
- Tuple versus list

### Sets

- Set creation
- Union, intersection, difference
- Set comprehension
- Membership and duplicate removal
- Mutable set versus `frozenset`

### Arrays

- Python `array` module
- Fixed data types
- NumPy arrays
- Array indexing and slicing
- Broadcasting
- Vectorized operations

### Practice

- Manage a shopping list
- Remove duplicates from a collection
- Find common elements in two lists
- Flatten a nested list
- Rotate an array
- Work with matrices

### Existing examples

- [Basics/data_structures/arr](Basics/data_structures/arr)
- [Basics/data_structures/lists](Basics/data_structures/lists)
- [Basics/data_structures/tuple](Basics/data_structures/tuple)
- [Basics/data_structures/set](Basics/data_structures/set)
- [numpy/array_demo.py](numpy/array_demo.py)

## 6. Dictionaries and Collections

### Concepts

- Creating dictionaries
- Accessing and updating values
- Keys and values
- Dictionary iteration
- Nested dictionaries
- Dictionary comprehension
- `Counter`, `defaultdict`, `OrderedDict`
- `namedtuple`, `deque`, `ChainMap`
- Choosing the correct collection

### Practice

- Count word frequency
- Store student records
- Build a phonebook
- Cache results
- Convert lists into lookup tables

### Existing examples

- [Basics/data_structures/collections](Basics/data_structures/collections)
- [Basics/data_structures/dict](Basics/data_structures/dict)
- [pyNotes/dictionary.py](pyNotes/dictionary.py)

## 7. Functions

### Concepts

- Function definition and calls
- Parameters and arguments
- Positional and keyword arguments
- Default parameters
- `*args` and `**kwargs`
- Return values
- Multiple return values
- Variable scope
- Global and nonlocal variables
- Recursive functions
- Lambda functions
- Closures
- Decorators
- Iterators and generators
- `yield`
- Type hints
- Docstrings

### Practice

- Organize a program into functions
- Build reusable validation functions
- Implement recursive factorial and Fibonacci functions
- Create a timer decorator
- Process large data using a generator

### Existing examples

- [Basics/funcs](Basics/funcs)
- [adv/lambda.py](adv/lambda.py)
- [adv/lambda_demo.py](adv/lambda_demo.py)

## 8. Modules and Packages

### Concepts

- `import` and `from ... import ...`
- Module search path
- Standard library modules
- Creating custom modules
- Python packages
- `__init__.py`
- `__name__ == "__main__"`
- Relative imports
- `pip`, virtual environments, and dependencies
- Module documentation

### Practice

- Split a program into modules
- Create a reusable package
- Install and use a third-party package
- Write a command-line utility

### Existing examples

- [Basics/moduleDemo](Basics/moduleDemo)

## 9. File Handling

### Concepts

- Opening and closing files
- Text and binary modes
- `read()`, `readline()`, and `readlines()`
- `write()` and `append()`
- Context managers
- File paths using `pathlib`
- Working with directories
- CSV, JSON, XML, and YAML
- Encoding and decoding
- Exception handling for file operations

### Practice

- Read and write text files
- Merge text or PDF files
- Import and export CSV data
- Parse JSON configuration
- Build a notes application

### Existing examples

- [adv/files](adv/files)
- [pyNotes](pyNotes)

## 10. Object-Oriented Programming

### Concepts

- Classes and objects
- Attributes and methods
- Constructors
- Instance, class, and static methods
- Encapsulation
- Properties
- Inheritance
- Multiple inheritance
- Method overriding
- Polymorphism
- Duck typing
- Abstract classes and methods
- Composition and aggregation
- Magic methods
- Dataclasses
- SOLID principles

### Practice

- Create `BankAccount` and `Student` classes
- Model a library or e-commerce system
- Implement an inheritance hierarchy
- Add operators using magic methods
- Refactor procedural code into classes

### Existing examples

- [adv/oop](adv/oop)
- [adv/ducktyping.py](adv/ducktyping.py)
- [adv/abstract.py](adv/abstract.py)
- [adv/monkey_patching.py](adv/monkey_patching.py)

## 11. Exception Handling and Debugging

### Concepts

- `try`, `except`, `else`, and `finally`
- Built-in exceptions
- Custom exceptions
- Exception chaining
- `raise`
- Assertions
- Logging
- Stack traces
- Debugging techniques
- Defensive programming

### Practice

- Handle invalid user input
- Log application errors
- Create domain-specific exceptions
- Debug a program using breakpoints

### Existing examples

- [adv/exHandling](adv/exHandling)

## 12. Functional and Advanced Language Features

### Concepts

- Pure functions
- `map()`, `filter()`, and `reduce()`
- Comprehensions
- Closures
- Partial functions
- Memoization
- Context managers
- Generators
- Decorators
- Descriptors
- Metaclasses
- Monkey patching
- Dynamic typing and type hints
- `typing` module
- `is`, `==`, mutable defaults, and scope traps

### Practice

- Build reusable decorators
- Implement an LRU cache
- Trace function execution
- Convert callbacks into functional pipelines

## 13. Data Structures and Algorithms

### Data Structures

- Arrays and lists
- Stacks
- Queues
- Deques
- Linked lists
- Hash tables and dictionaries
- Trees
- Graphs
- Heaps

### Algorithms

- Linear and binary search
- Bubble, selection, and insertion sort
- Merge sort and quick sort
- Recursion
- Two-pointer techniques
- Sliding window
- Greedy algorithms
- Dynamic programming
- Backtracking
- Basic graph traversal
- Time and space complexity
- Big O notation

### Practice

- Implement each structure from scratch
- Solve 1-3 small problems daily
- Analyze complexity before coding
- Compare standard library solutions

### Existing examples

- [Basics/data_structures/algorithms](Basics/data_structures/algorithms)
- [Basics/data_structures/arr](Basics/data_structures/arr)
- [Basics/data_structures/lists](Basics/data_structures/lists)

## 14. Concurrency and Parallelism

### Concepts

- Processes and threads
- Global Interpreter Lock
- `threading`
- `multiprocessing`
- `concurrent.futures`
- `asyncio`
- Coroutines and tasks
- `async` and `await`
- Locks and semaphores
- Queues
- Race conditions
- Deadlocks
- CPU-bound versus I/O-bound work

### Practice

- Download multiple files concurrently
- Count files using processes
- Create an asynchronous API client
- Synchronize shared resources
- Build a threaded chat server

### Existing examples

- [adv/thread](adv/thread)

## 15. Networking and APIs

### Concepts

- HTTP basics
- Requests and responses
- REST APIs
- JSON
- HTTP methods and status codes
- Authentication and API keys
- `requests` library
- WebSockets
- URL parameters and headers
- Socket programming
- Pagination and rate limits
- Secure credential handling

### Practice

- Call a public API
- Build a weather client
- Create a REST API
- Implement basic authentication
- Add retry and timeout handling

### Existing examples

- [adv/network](adv/network)
- [projs/api.py](projs/api.py)

## 16. Databases

### Concepts

- Tables and relationships
- Primary and foreign keys
- SQL basics
- CRUD operations
- Joins and indexes
- Transactions
- SQL injection prevention
- SQLite
- PostgreSQL
- SQLAlchemy or Django ORM
- Migrations

### Practice

- Create a student database
- Build CRUD operations
- Query related tables
- Add transactions
- Connect Python to PostgreSQL

### Existing examples

- [adv/db](adv/db)

## 17. Testing and Code Quality

### Concepts

- Unit testing
- `unittest` and `pytest`
- Test fixtures
- Mocking
- Test-driven development
- Integration and end-to-end testing
- Code coverage
- PEP 8
- Type checking
- Linting and formatting
- Docstrings
- Continuous integration
- Logging and observability

### Practice

- Write tests for functions and classes
- Test error conditions
- Use fixtures
- Run coverage reports
- Format and lint a project

### Existing examples

- [test](test)

## 18. Web Development

### Flask

- Routes and views
- Templates and forms
- Static files
- Sessions
- Request and response objects
- Flask extensions
- Database integration
- Deployment basics

### Django

- Projects and applications
- Models
- Migrations
- Views and templates
- Forms
- Django ORM
- Authentication
- REST framework
- Admin interface
- Deployment

### Practice

- Build a portfolio website
- Create a to-do application
- Implement user authentication
- Build a CRUD REST API
- Deploy an application

### Existing examples

- [flask_steps.py](flask_steps.py)
- [dj_steps.py](dj_steps.py)

## 19. Data Analysis

### NumPy

- Arrays and shapes
- Indexing and slicing
- Broadcasting
- Aggregation
- Linear algebra
- Random data

### Pandas

- Series and DataFrames
- Importing CSV and Excel files
- Filtering and sorting
- Groupby
- Merging and joining
- Handling missing data
- Data cleaning
- Visualization

### Practice

- Analyze a CSV dataset
- Clean missing values
- Calculate grouped summaries
- Build charts
- Export a report

### Existing examples

- [numpy](numpy)
- [pandas](pandas)
- [jupyter_notes](jupyter_notes)

## 20. Data Visualization

### Concepts

- Matplotlib
- Seaborn
- Plot types
- Labels and legends
- Subplots
- Color and accessibility
- Interactive charts
- Dashboard basics

### Practice

- Plot sales trends
- Create a histogram
- Compare categories
- Build a small dashboard

## 21. Machine Learning

### Concepts

- Data collection and cleaning
- Feature engineering
- Training and testing sets
- Supervised and unsupervised learning
- Linear and logistic regression
- Decision trees
- Random forests
- K-means
- Neural networks
- Model evaluation
- Overfitting and underfitting
- Cross-validation
- Scikit-learn pipelines
- TensorFlow and PyTorch fundamentals
- Saving and loading models

### Practice

- Predict advertising sales
- Classify images
- Detect spam
- Analyze restaurant reviews
- Build an LSTM model

### Existing examples

- [AI_ML](AI_ML)

## 22. GUI and Desktop Applications

### Concepts

- Event-driven programming
- Tkinter widgets
- Layout management
- Input validation
- Dialog boxes
- Menus and actions
- Threading in a GUI

### Practice

- Build a calculator
- Create a timer
- Build a file manager
- Make a form application

### Existing examples

- [turtl](turtl)
- [adv/countdown_timer.py](adv/countdown_timer.py)

## 23. DevOps and Deployment

### Concepts

- Git and GitHub
- Branches and pull requests
- Environment variables
- Docker basics
- Linux commands
- Process management
- Logging and monitoring
- Cloud hosting
- CI/CD pipelines
- Application configuration
- Security basics

### Practice

- Publish a project on GitHub
- Dockerize a Python application
- Automate tests in CI
- Deploy an API or web application
- Manage secrets securely

## 24. Design Patterns and Software Engineering

### Concepts

- Separation of concerns
- DRY, KISS, and YAGNI
- SOLID principles
- Repository pattern
- Factory and strategy patterns
- Observer pattern
- Dependency injection
- Clean architecture
- Readable and maintainable code
- Code reviews

### Practice

- Refactor a large script
- Introduce interfaces or protocols
- Separate UI, business logic, and data access
- Write maintainable tests

## 25. Capstone Projects

Complete at least one project from each level:

### Beginner

- Console calculator
- Number guessing game
- Student record manager
- Text file analyzer
- QR code generator
- PDF merger

### Intermediate

- REST API with database
- Web scraping application
- Expense tracker
- Blog or to-do platform
- Data analysis dashboard
- Multithreaded file downloader

### Advanced

- Authentication-enabled microservice
- Real-time chat application
- Machine learning prediction service
- Automated trading or monitoring system
- Deployable SaaS application
- Async distributed task processor

## 26. Learning Schedule

### 12-Week Beginner Plan

| Week | Focus |
| --- | --- |
| 1 | Setup, syntax, variables, operators |
| 2 | Control flow and loops |
| 3 | Strings and regular expressions |
| 4 | Lists, tuples, sets, and dictionaries |
| 5 | Functions and modules |
| 6 | File handling |
| 7 | Exceptions and debugging |
| 8 | Object-oriented programming |
| 9 | Data structures and algorithms |
| 10 | Testing and code quality |
| 11 | SQL or Flask basics |
| 12 | Beginner capstone project |

## 27. Daily Practice System

- Spend 30-45 minutes learning one concept
- Spend 30-45 minutes writing code without copying
- Spend 15-20 minutes reviewing notes
- Solve 1-2 algorithm problems
- Commit or save the day's code
- Explain the concept in your own words

## 28. Progress Checklist

- [ ] I can install Python and manage virtual environments
- [ ] I can write programs using all control-flow structures
- [ ] I understand each built-in collection
- [ ] I can write and reuse functions
- [ ] I can create modules and packages
- [ ] I can read and write files
- [ ] I can handle exceptions
- [ ] I can create and use classes
- [ ] I understand recursion and basic algorithms
- [ ] I understand time and space complexity
- [ ] I can use Git and GitHub
- [ ] I can use pytest or unittest
- [ ] I can build a database-backed application
- [ ] I can build and consume APIs
- [ ] I can analyze data with NumPy and Pandas
- [ ] I can train and evaluate a basic ML model
- [ ] I can deploy a working Python project
