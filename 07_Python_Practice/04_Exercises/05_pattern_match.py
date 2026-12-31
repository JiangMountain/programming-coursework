import re


def is_pattern_match(s: str, pattern: str) -> bool:
    r"""处理转义字符，确保 *、?、\ 以正确方式匹配"""

    def escape_special_chars(pattern):
        result = []
        i = 0
        while i < len(pattern):
            if pattern[i] == "\\" and i + 1 < len(pattern):  # 处理转义字符
                result.append(re.escape(pattern[i + 1]))
                i += 2
            elif pattern[i] == "*":
                result.append(".*")  # `*` → 任意多个字符
                i += 1
            elif pattern[i] == "?":
                result.append(".")  # `?` → 任意单个字符
                i += 1
            else:
                result.append(re.escape(pattern[i]))  # 转义字母、数字等
                i += 1
        return "".join(result)

    pattern_regex = "^" + escape_special_chars(pattern) + "$"  # 完全匹配
    return bool(re.fullmatch(pattern_regex, s))


# 测试用例
print(is_pattern_match("hello", "h*lo"))  # True
print(is_pattern_match("hello", "h*o"))  # True
print(is_pattern_match("hello", r"h\*o"))  # False （\* 代表字面上的 *，但实际没有匹配）
print(is_pattern_match("hello", r"h\\ello"))  # True
print(is_pattern_match("abc", "a*c"))  # True
print(is_pattern_match("abc", "a*d"))  # False