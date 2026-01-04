import art
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
print(art.logo)
# def encrypt(original_text, shift_amount):
#     display = ""
#     for letter in original_text:
#        shift_position = alphabet.index(letter) + shift_amount
#        shift_position %= len(alphabet)
#        display += alphabet[shift_position]
#     print(f"Your encrypt message is: {display}")

# def decrypt(original_text, shift_amount): #hello
#     display = ""
#     for letter in original_text:
#        shift_position = alphabet.index(letter) - shift_amount
#        if shift_position < 0:
#            shift_position += 26
#        shift_position %= len(alphabet)
#        display += alphabet[shift_position]
#     print(f"Your decrypt message {display}")


def caeser_cipher(encoded_or_decoded, original_text, shift_amount):
    output_text = ""
    if encoded_or_decoded == "decode":
        shift_amount *= -1
    for letter in original_text:
        if letter not in alphabet:
            output_text += letter
        else:
            shift_position = alphabet.index(letter) + shift_amount
            if shift_position < 0:
                shift_position += 26
            shift_position %= len(alphabet)
            output_text += alphabet[shift_position]
    print(f"Here is your {encoded_or_decoded}d result {output_text}")

confirmation = True
while confirmation:
    direction = str(input("Type encode to 'encrypt', decode to 'decrypt'\n")).lower()
    text = input("Type your message: \n").lower()
    shift = int(input("Type the shift number: \n"))
    caeser_cipher(direction, text, shift)
    restart = input("Type 'yes' if you want to go again or 'no' if you want to go:\n").lower()
    if restart == "no":
        confirmation = False
        print("Goodbye")


