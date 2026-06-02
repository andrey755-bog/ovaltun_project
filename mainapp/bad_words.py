BAD_WORDS = [
    'жопа',
    'сука',
    'бля',
    'блять',
    'хуй',
    'хер',
    'пизда',
    'ебать',
    'еба',
    'нахуй',
    'похуй',
    'залупа',
    'мудак',
    'говно',
    'дерьмо',
    'редиска',
    'дурак',
    'идиот',
    'кретин',
    'дебил',
    'урод',
]

def contains_bad_words(text):
    if not text:
        return False
    text_lower = text.lower()
    for word in BAD_WORDS:
        if word in text_lower:
            return True
    return False

def censor_bad_words(text):
    if not text:
        return text
    text_lower = text
    for word in BAD_WORDS:
        if word in text_lower.lower():
            text_lower = text_lower.replace(word, '***')
            text_lower = text_lower.replace(word.capitalize(), '***')
            text_lower = text_lower.replace(word.upper(), '***')
    return text_lower