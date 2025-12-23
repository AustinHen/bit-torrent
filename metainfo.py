import bencoding 
import os
import hashlib

def generate_metainfo(name, piece_length, file_path, announce):
    ret = {'announce' : announce, 'info': {}}

    ret['info']['name'] = name
    ret['info']['piece length'] = piece_length

    with open(file_path) as file:
        s = file.read().encode()
    to_hash = [s[i:i+piece_length] for i in range(0, len(s), piece_length)]
    ret['info']['pieces'] = list(map(lambda x: hashlib.sha1(x).hexdigest(), to_hash))
    ret['info']['length'] = len(s)

    return bencoding.to_bencode(ret)
   
