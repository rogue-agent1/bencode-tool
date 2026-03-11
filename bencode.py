#!/usr/bin/env python3
"""BitTorrent bencode encoder/decoder."""
import sys
def decode(data,i=0):
    if data[i:i+1]==b'i':
        end=data.index(b'e',i); return int(data[i+1:end]),end+1
    elif data[i:i+1]==b'l':
        lst=[]; i+=1
        while data[i:i+1]!=b'e': val,i=decode(data,i); lst.append(val)
        return lst,i+1
    elif data[i:i+1]==b'd':
        dct={}; i+=1
        while data[i:i+1]!=b'e':
            key,i=decode(data,i); val,i=decode(data,i); dct[key]=val
        return dct,i+1
    else:
        colon=data.index(b':',i); n=int(data[i:colon]); s=data[colon+1:colon+1+n]
        return s,colon+1+n
def encode(obj):
    if isinstance(obj,int): return f'i{obj}e'.encode()
    if isinstance(obj,(bytes,str)):
        b=obj.encode() if isinstance(obj,str) else obj; return f'{len(b)}:'.encode()+b
    if isinstance(obj,list): return b'l'+b''.join(encode(x) for x in obj)+b'e'
    if isinstance(obj,dict): return b'd'+b''.join(encode(k)+encode(v) for k,v in sorted(obj.items()))+b'e'
# Demo
data={'name':'test.txt','length':12345,'pieces':[b'abc',b'def']}
encoded=encode(data)
decoded,_=decode(encoded)
print(f"Original: {data}\nEncoded: {encoded}\nDecoded: {decoded}")
