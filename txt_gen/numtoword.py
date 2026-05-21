def number_to_words(my_number):
    place = ["", "", " Thousand ", " Million ", " Billion "]

    def get_digit(digit):
        digits = {
            1: "One",
            2: "Two",
            3: "Three",
            4: "Four",
            5: "Five",
            6: "Six",
            7: "Seven",
            8: "Eight",
            9: "Nine"
        }
        return digits.get(int(digit), "")

    def get_tens(tens_text):
        tens_text = str(tens_text).zfill(2)

        if tens_text[0] == "1":
            teens = {
                "10": "Ten",
                "11": "Eleven",
                "12": "Twelve",
                "13": "Thirteen",
                "14": "Fourteen",
                "15": "Fifteen",
                "16": "Sixteen",
                "17": "Seventeen",
                "18": "Eighteen",
                "19": "Nineteen"
            }
            return teens.get(tens_text, "")
        else:
            tens_words = {
                "2": "Twenty ",
                "3": "Thirty ",
                "4": "Forty ",
                "5": "Fifty ",
                "6": "Sixty ",
                "7": "Seventy ",
                "8": "Eighty ",
                "9": "Ninety "
            }

            return tens_words.get(tens_text[0], "") + get_digit(tens_text[1])

    def get_hundreds(number):
        result = ""

        number = str(number).zfill(3)

        if int(number) == 0:
            return ""

        if number[0] != "0":
            result += get_digit(number[0]) + " Hundred "

        if number[1] != "0":
            result += get_tens(number[1:])
        else:
            result += get_digit(number[2])

        return result

    my_number = str(my_number)

    if "." in my_number:
        integer_part, decimal_part = my_number.split(".")
        cents = get_tens((decimal_part + "00")[:2])
    else:
        integer_part = my_number
        cents = ""

    count = 1
    dollars = ""

    while integer_part:
        temp = get_hundreds(integer_part[-3:])

        if temp:
            dollars = temp + place[count] + dollars

        integer_part = integer_part[:-3]
        count += 1

    if dollars == "":
        dollars = "Zero"

    return dollars.strip() + " And " + cents.strip() + " Only"


# Example

print(number_to_words(1234567.89))