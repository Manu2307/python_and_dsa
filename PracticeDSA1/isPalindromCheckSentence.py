#"A man, a plan, a canal: Panama"

def is_palindrome(sentence):
    cleaned_sent = ''.join([i for i in sentence if i.isalnum()]).lower()
    return cleaned_sent == cleaned_sent[::-1]
print(is_palindrome("A man, a plan, a canal: Panama"))