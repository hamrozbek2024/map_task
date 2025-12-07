from functools import reduce
import string


# 1 — Funksiya pipeline (compose)
def apply_pipeline(lst, funcs):
    return list(
        map(
            lambda x: reduce(lambda v, f: f(v), funcs, x),
            lst
        )
    )


# 2 — Matritsa transpozitsiyasi (map bilan)
def transpose(matrix):
    return list(map(list, zip(*matrix)))


# 3 — Map + index (value * (index+1))
def map_with_index(lst):
    return list(map(lambda t: t[1] * (t[0] + 1), enumerate(lst)))


# 4 — Nested dict list: price oshirish
def increase_prices(items):
    return list(
        map(lambda item: {**item, "price": item["price"] * 1.1}, items)
    )


# 5 — Map + filter: juftlar faktoriali
def even_factorials(nums):
    def factorial(n):
        return reduce(lambda a, b: a * b, range(1, n + 1), 1)

    evens = filter(lambda x: x % 2 == 0, nums)
    return list(map(factorial, evens))


# 6 — Map bilan unique so‘zlar soni
def count_unique_words(sentences):
    tbl = str.maketrans("", "", string.punctuation)

    def process(s):
        cleaned = s.translate(tbl).lower().split()
        return len(set(cleaned))

    return list(map(process, sentences))


# 7 — Sliding window (map bilan)
def sliding_apply(lst, k, func):
    windows = map(lambda i: lst[i:i+k], range(len(lst)-k+1))
    return list(map(func, windows))


# 8 — Polinom baholash (Horner, map bilan)
def evaluate_poly(coeffs, x):
    return reduce(lambda acc, c: acc * x + c, coeffs)


# 9 — Deep transform (hamma sonlarni 2 ga ko‘paytirish)
def deep_double(obj):
    if isinstance(obj, dict):
        return {k: deep_double(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return list(map(deep_double, obj))
    elif isinstance(obj, (int, float)):
        return obj * 2
    return obj


# 10 — Map orqali custom cipher qo‘llash
def apply_cipher(texts, mapping):
    def encode_word(word):
        return "".join(mapping.get(ch, ch) for ch in word)

    return list(map(encode_word, texts))
