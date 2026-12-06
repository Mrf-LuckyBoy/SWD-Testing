"""
เขียบนโปรแกรมแปลงตัวเลยเป็นคำอ่านภาษาไทย

[Input]
number: positive number rang from 0 to 10_000_000

[Output]
num_text: string of thai number call

[Example 1]
input = 101
output = หนึ่งร้อยเอ็ด

[Example 2]
input = -1
output = number can not less than 0
"""


class Solution:

    MAX_NUMBER = 10000000

    DIGIT_MAP = {
        "1": "หนึ่ง",
        "2": "สอง",
        "3": "สาม",
        "4": "สี่",
        "5": "ห้า",
        "6": "หก",
        "7": "เจ็ด",
        "8": "แปด",
        "9": "เก้า"
    }

    POSITION_MAP = {
        0: "",
        1: "สิบ",
        2: "ร้อย",
        3: "พัน",
        4: "หมื่น",
        5: "แสน",
        6: "ล้าน"
    }

    def number_to_thai_text(self, digit: str, position: int) -> str:

        if digit == "0":
            return ""

        if position == 0 and digit == "1":
            return "เอ็ด"

        if position == 1:
            if digit == "1":
                return "สิบ"
            if digit == "2":
                return "ยี่สิบ"

        return self.DIGIT_MAP[digit] + self.POSITION_MAP[position]


    def number_to_thai(self, number: int) -> str:

        if number < 0:
            return "number can not less than 0"

        if number == 0:
            return "ศูนย์"

        if number == 1:
            return "หนึ่ง"

        if number > self.MAX_NUMBER:
            return "out of positive number range"

        if number == self.MAX_NUMBER:
            return "สิบล้าน"

        result = ""
        number_str = str(number)
        number_length = len(number_str)

        for index in range(number_length):
            digit = number_str[index]
            position = number_length-index-1
            result += self.number_to_thai_text(digit, position)

        return result

print(Solution().number_to_thai(21))
