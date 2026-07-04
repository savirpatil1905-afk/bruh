print('--- Study Menu ---')
print('1. Data Type Variables')
print('2. Operators')
print('3. Functions')

choice = input('Select a category (1-3): ')

# Data for questions and answers
data = {
    '1': [
        ('What is a string?', 'A sequence of characters.'),
        ('What is an int?', 'A whole number.'),
        ('What is a float?', 'A decimal number.'),
        ('What is a bool?', 'True or False.'),
        ('What is a list?', 'A collection of items.')
    ],
    '2': [
        ('What is +?', 'Addition.'),
        ('What is %?', 'Modulo (remainder).'),
        ('What is ==?', 'Check equality.'),
        ('What is and?', 'Logical AND.'),
        ('What is **?', 'Exponentiation.')
    ],
    '3': [
        ('What is a function?', 'Reusable code block.'),
        ('Keyword to define?', 'def'),
        ('What is return?', 'Sends a value back.'),
        ('What are args?', 'Inputs to a function.'),
        ('What is lambda?', 'Anonymous function.')
    ]
}

if choice in data:
    questions = data[choice]
    print('\n--- Questions ---')
    for i, q in enumerate(questions, 1):
        print(f'{i}. {q[0]}')
    
    q_choice = int(input('Pick a question (1-5): ')) - 1
    if 0 <= q_choice < 5:
        print(f'\nANSWER: {questions[q_choice][1]}')
    else:
        print('Invalid question.')
else:
    print('Invalid category.')