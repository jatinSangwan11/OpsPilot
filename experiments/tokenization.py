"""Inspect how text becomes tokens and is reconstructed without data loss.

Text length and token usage are not the same: equal-length strings can produce
different token counts depending on their content and the selected encoding.
For the same text and encoding, the token IDs and count are deterministic.

Tokens can include spaces or punctuation, and a single Unicode character can
span multiple tokens. Individual token bytes may not decode independently;
decoding the complete sequence should reproduce the original valid Unicode text.
Measure tokens with the appropriate tokenizer when budgeting context and cost.
"""

import tiktoken

# tiktoken converts text to token IDs and converts those IDs back to text.


def inspect_text(text: str, encoding: tiktoken.Encoding) -> None:
    utf8_bytes: bytes = text.encode("utf-8")
    token_ids: list[int] = encoding.encode(text)
    decoded_text: str = encoding.decode(token_ids, errors="strict")

    print("Encoding:", encoding.name)
    print("Original text:", repr(text))
    print("Unicode code points:", len(text))
    print("UTF-8 bytes:", utf8_bytes)
    print("UTF-8 byte count:", len(utf8_bytes))
    print("Token IDs:", token_ids)
    print("Token count:", len(token_ids))
    print("Decoded text:", repr(decoded_text))
    print("Round-trip matches:", decoded_text == text)

    for token_id in token_ids:
        token_bytes: bytes = encoding.decode_single_token_bytes(token_id)
        try:
            token_text = token_bytes.decode("utf-8", errors="strict")
        except UnicodeDecodeError:
            token_text = "<incomplete UTF-8 sequence>"

        print(
            f"token_id: {token_id}, token_bytes: {token_bytes!r}, "
            f"token_text: {token_text!r}"
        )

"""
so the text will be converted into the bytes here and those bytes are concatenated in such 
a manner that a matching token_id is present in the vocabulary and that returns us the tokenIds
"""



"""
    Token ID 4729
    ↓ decode_single_token_bytes()
    b' database'              ← bytes represented by this token
        ↓ .decode("utf-8")
    ' database'               ← this token's text fragment
    """

if __name__ == "__main__":
    encoding = tiktoken.get_encoding("cl100k_base")
    examples: list[tuple[str, str]] = [
        ("English", "The database connection has failed."),
        ("Emoji", "🚨 Database error 🔥"),
        ("Hindi", "डेटाबेस कनेक्शन विफल हो गया है।"),
        ("Python code", "def get_connection(): return pool.acquire()"),
        ("Number", "12345678901234567890"),
        ("Error identifier", "ECONNREFUSED:5432"),
        ("Trace identifier", "trace_id=9fa83c127b"),
        ("JSON", '{"service":"payment","status":500}'),
    ]
    for label, text in examples:
        print(f"\n--- {label} ---")
        inspect_text(text, encoding)

