#!/usr/bin/env python3
"""BitTorrent bencode encoder/decoder."""
import sys, json

def decode(data, pos=0):
    if data[pos:pos+1] == b'i':
        end = data.index(b'e', pos)
        return int(data[pos+1:end]), end+1
    elif data[pos:pos+1] == b'l':
        lst, pos = [], pos+1
        while data[pos:pos+1] != b'e':
            val, pos = decode(data, pos)
            lst.append(val)
        return lst, pos+1
    elif data[pos:pos+1] == b'd':
        d, pos = {}, pos+1
        while data[pos:pos+1] != b'e':
            key, pos = decode(data, pos)
            val, pos = decode(data, pos)
            d[key.decode() if isinstance(key, bytes) else key] = val
        return d, pos+1
    else:
        colon = data.index(b':', pos)
        n = int(data[pos:colon])
        s = data[colon+1:colon+1+n]
        try: s = s.decode()
        except: pass
        return s, colon+1+n

def encode(obj):
    if isinstance(obj, int): return f'i{obj}e'.encode()
    elif isinstance(obj, str): return f'{len(obj)}:{obj}'.encode()
    elif isinstance(obj, bytes): return f'{len(obj)}:'.encode() + obj
    elif isinstance(obj, list): return b'l' + b''.join(encode(i) for i in obj) + b'e'
    elif isinstance(obj, dict): return b'd' + b''.join(encode(k)+encode(v) for k,v in sorted(obj.items())) + b'e'

def make_json_safe(obj):
    if isinstance(obj, bytes): return obj.hex()
    if isinstance(obj, dict): return {k: make_json_safe(v) for k,v in obj.items()}
    if isinstance(obj, list): return [make_json_safe(i) for i in obj]
    return obj

if __name__ == '__main__':
    if len(sys.argv) < 2: print("Usage: bencode.py <decode FILE | encode JSON>"); sys.exit(1)
    if sys.argv[1] == 'decode':
        data = open(sys.argv[2], 'rb').read()
        result, _ = decode(data)
        print(json.dumps(make_json_safe(result), indent=2))
    elif sys.argv[1] == 'encode':
        obj = json.loads(' '.join(sys.argv[2:]))
        sys.stdout.buffer.write(encode(obj))
