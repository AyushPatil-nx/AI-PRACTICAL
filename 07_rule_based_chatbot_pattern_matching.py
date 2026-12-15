import re

rules = {
    r'\b(hi|hello|hey)\b': 'Hello! How can I help?',
    r'\bname\b': 'My name is EchoBot.',
    r'\bhelp\b': 'Tell me what you need.',
    r'\b(ai|artificial intelligence)\b': 'AI means Artificial Intelligence.'
}

print('EchoBot: Type bye to exit')
while True:
    msg = input('You: ').lower().strip()
    if msg in ('bye', 'exit'):
        print('EchoBot: Goodbye!')
        break
    reply = 'Sorry, I did not understand.'
    for pattern, answer in rules.items():
        if re.search(pattern, msg):
            reply = answer
            break
    print('EchoBot:', reply)
