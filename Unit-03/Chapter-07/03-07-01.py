message = input()
cipher_key = int(input())

for i in range(0, len(message)):
    if message[i].isalpha() == True:
        ord_message = ord(message[i]) + cipher_key
        encrypted_message = chr(ord_message)
        if 64 < ord_message < 91:
            pass
        else: #for alphebet looping
            if ord_message < 65:
                difference = 65 - ord_message
                encrypted_message = chr(91 - difference)
            elif ord_message > 90:
                difference = ord_message - 90
                encrypted_message = chr(64 + difference)
        print(encrypted_message, end='')
    elif message[i] == ' ':
        print(' ', end='')

