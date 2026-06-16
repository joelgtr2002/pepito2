import json
import zlib
import unicodedata
import re
from typing import Dict, Tuple

# Cargar alphabets saneado
with open("alphabets.cleaned.json", "r", encoding="utf-8") as f:
    ALPHABETS = json.load(f)

# Conjunto de todos los caracteres homoglifos reales (variantes) y sus mayúsculas
HOMOGLYPH_SET = set()
for variants in ALPHABETS.values():
    for v in variants:
        HOMOGLYPH_SET.add(v)
        HOMOGLYPH_SET.add(v.upper())

ZW0 = '\u200B'
ZW1 = '\u200C'

def normalize_nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)

def text_to_bits(text: str) -> str:
    return ''.join(format(b, '08b') for b in text.encode('utf-8'))

def bits_to_text(bits: str) -> str:
    if len(bits) % 8 != 0:
        raise ValueError("Bits length not multiple of 8")
    data = bytes(int(bits[i:i+8], 2) for i in range(0, len(bits), 8))
    return data.decode('utf-8')

def crc32_bits(text: str) -> str:
    checksum = zlib.crc32(text.encode('utf-8')) & 0xffffffff
    return format(checksum, '032b')

def build_homoglyph_tables(groups: Dict[str, list]) -> Tuple[Dict[int, int], Dict[str, str]]:
    to_hg = {}
    from_hg = {}
    for base, lst in groups.items():
        base_lower = base
        base_upper = base_lower.upper()
        if lst:
            hg = lst[0]
            hg_upper = hg.upper()
            to_hg[ord(base_lower)] = ord(hg)
            to_hg[ord(base_upper)] = ord(hg_upper)
            for variant in lst:
                from_hg[variant] = base_lower
                from_hg[variant.upper()] = base_lower
            from_hg[base_lower] = base_lower
            from_hg[base_upper] = base_lower
        else:
            from_hg[base_lower] = base_lower
            from_hg[base_upper] = base_lower
    return to_hg, from_hg

TO_HG_TABLE, FROM_HG = build_homoglyph_tables(ALPHABETS)

# Capacidades
def get_homoglyph_capacity(text: str) -> int:
    count = 0
    for ch in text:
        if ch in FROM_HG:
            count += 1
        elif ch.lower() in ALPHABETS:
            count += 1
    return count

def get_space_capacity(text: str) -> int:
    tokens = re.split(r'(\s+)', text)
    cap = 0
    for i in range(1, len(tokens)-1, 2):
        tok = tokens[i]
        if '\n' in tok or '\t' in tok:
            continue
        cap += 1
    return cap

def get_zw_capacity(text: str) -> int:
    positions = 0
    for i in range(len(text)-1):
        if not text[i].isspace() and not text[i+1].isspace():
            positions += 1
    return positions

# HOMOGLYPH (CORREGIDO)
def embed_homoglyph(text: str, bits: str) -> str:
    out = []
    idx = 0
    for ch in text:
        if idx < len(bits):
            lower = ch.lower()
            if ch in FROM_HG or lower in ALPHABETS:
                bit = bits[idx]

                # CORRECCIÓN: usar la base latina aunque el carácter sea cirílico
                base_char = FROM_HG.get(ch, lower)

                hg_list = ALPHABETS.get(base_char)
                if bit == '0':
                    if hg_list:
                        hg = hg_list[0]
                        out_ch = hg.upper() if ch.isupper() else hg
                    else:
                        out_ch = ch
                else:
                    out_ch = base_char.upper() if ch.isupper() else base_char

                out.append(out_ch)
                idx += 1
                continue

        out.append(ch)

    if idx < len(bits):
        raise ValueError("Insufficient capacity to embed using homoglyphs.")
    return ''.join(out)

def extract_homoglyph(text: str, nbits: int) -> str:
    bits = []
    for ch in text:
        if len(bits) >= nbits:
            break
        if ch in HOMOGLYPH_SET:
            bits.append('0')
        elif ch.lower() in ALPHABETS:
            bits.append('1')
    return ''.join(bits)

# SPACES
def embed_spaces(text: str, bits: str) -> str:
    tokens = re.split(r'(\s+)', text)
    out = []
    idx = 0
    for tok in tokens:
        if tok.isspace() and idx < len(bits):
            if '\n' in tok or '\t' in tok:
                out.append(tok)
            else:
                out.append('  ' if bits[idx] == '1' else ' ')
                idx += 1
        else:
            out.append(tok)
    if idx < len(bits):
        raise ValueError("Insufficient capacity to embed using spaces.")
    return ''.join(out)

def extract_spaces(text: str, nbits: int) -> str:
    bits = []
    for m in re.finditer(r'(?<=\S)( +)(?=\S)', text):
        if len(bits) >= nbits:
            break
        bits.append('1' if len(m.group(1)) >= 2 else '0')
    return ''.join(bits)

# ZERO WIDTH
def embed_zw(text: str, bits: str) -> str:
    out = []
    idx = 0
    for i, ch in enumerate(text):
        out.append(ch)
        if idx < len(bits):
            if i < len(text) - 1 and not ch.isspace() and not text[i+1].isspace():
                out.append(ZW1 if bits[idx] == '1' else ZW0)
                idx += 1
    if idx < len(bits):
        raise ValueError("Insufficient capacity to embed using zero-width.")
    return ''.join(out)

def extract_zw(text: str, nbits: int) -> str:
    bits = []
    for ch in text:
        if len(bits) >= nbits:
            break
        if ch == ZW0:
            bits.append('0')
        elif ch == ZW1:
            bits.append('1')
    return ''.join(bits)

# HYBRID
def embed_hybrid(text: str, bits: str) -> str:
    cap_hg = get_homoglyph_capacity(text)
    cap_sp = get_space_capacity(text)
    if cap_hg < 32:
        raise ValueError("Hybrid method requires at least 32 homoglyph carriers for the header.")
    if cap_hg + cap_sp < len(bits):
        raise ValueError("Hybrid capacity insufficient.")
    head = bits[:cap_hg]
    tail = bits[cap_hg:]
    stego = embed_homoglyph(text, head)
    if tail:
        stego = embed_spaces(stego, tail)
    return stego

def extract_hybrid(text: str, nbits: int) -> str:
    cap_hg = get_homoglyph_capacity(text)
    hg_bits = extract_homoglyph(text, min(nbits, cap_hg))
    if len(hg_bits) >= nbits:
        return hg_bits[:nbits]
    remaining = nbits - len(hg_bits)
    sp_bits = extract_spaces(text, remaining)
    return hg_bits + sp_bits

# API principal
def embed_message(text: str, message: str, method: str, debug: bool = False) -> str:
    text = normalize_nfc(text)
    msg_bits = text_to_bits(message)
    crc_bits = crc32_bits(message)
    length_bits = format(len(msg_bits), '032b')
    full = length_bits + crc_bits + msg_bits
    if debug:
        print("DEBUG embed: msg_bits_len =", len(msg_bits))
        print("DEBUG embed: total_bits_to_write =", len(full))
    if method == "homoglyph":
        if len(full) > get_homoglyph_capacity(text):
            raise ValueError("Insufficient capacity in homoglyphs.")
        return embed_homoglyph(text, full)
    elif method == "spaces":
        if len(full) > get_space_capacity(text):
            raise ValueError("Insufficient capacity in spaces.")
        return embed_spaces(text, full)
    elif method == "zero-width":
        if len(full) > get_zw_capacity(text):
            raise ValueError("Insufficient capacity in zero-width.")
        return embed_zw(text, full)
    elif method == "hybrid":
        return embed_hybrid(text, full)
    else:
        raise ValueError("Unknown method.")

def extract_message(text: str, method: str, debug: bool = False) -> str:
    header_bits = 64
    if method == "homoglyph":
        header = extract_homoglyph(text, header_bits)
    elif method == "spaces":
        header = extract_spaces(text, header_bits)
    elif method == "zero-width":
        header = extract_zw(text, header_bits)
    elif method == "hybrid":
        header = extract_hybrid(text, header_bits)
    else:
        raise ValueError("Unknown method.")
    if debug:
        print("DEBUG extract: header_len =", len(header))
    if len(header) < 64:
        raise ValueError("Could not extract complete header.")
    msg_len = int(header[:32], 2)
    crc_expected = header[32:64]
    total_bits = 64 + msg_len
    if debug:
        print("DEBUG extract: msg_len_bits =", msg_len)
        print("DEBUG extract: total_bits_expected =", total_bits)
    if method == "homoglyph":
        bits = extract_homoglyph(text, total_bits)
    elif method == "spaces":
        bits = extract_spaces(text, total_bits)
    elif method == "zero-width":
        bits = extract_zw(text, total_bits)
    elif method == "hybrid":
        bits = extract_hybrid(text, total_bits)
    if len(bits) < total_bits:
        raise ValueError("Could not extract all bits from the message.")
    msg_bits = bits[64:]
    message = bits_to_text(msg_bits)
    if crc32_bits(message) != crc_expected:
        raise ValueError("Invalid CRC: the message is corrupted.")
    return message
