'''
Strings are length-prefixed base ten followed by a colon and the string. For example 4:spam corresponds to 'spam'.

Integers are represented by an 'i' followed by the number in base 10 followed by an 'e'. For example i3e corresponds to 3 and i-3e corresponds to -3. Integers have no size limitation. i-0e is invalid. All encodings with a leading zero, such as i03e, are invalid, other than i0e, which of course corresponds to 0.

Lists are encoded as an 'l' followed by their elements (also bencoded) followed by an 'e'. For example l4:spam4:eggse corresponds to ['spam', 'eggs'].

Dictionaries are encoded as a 'd' followed by a list of alternating keys and their corresponding values followed by an 'e'. For example, d3:cow3:moo4:spam4:eggse corresponds to {'cow': 'moo', 'spam': 'eggs'} and d4:spaml1:a1:bee corresponds to {'spam': ['a', 'b']}. Keys must be strings and appear in sorted order (sorted as raw strings, not alphanumerics).
'''
def to_bencode(data):
    if type(data) is str:
        return (str(len(data)) + ':' + data)
    elif type(data) is int:
        return ('i' +str(data) + 'e')
    elif type(data) is list:
        return ('l' + ''.join([to_bencode(x) for x in data]) + 'e')
    elif type(data) is dict:
        return ('d' + ''.join([to_bencode(k) + to_bencode(v) for k, v in data.items()]) + 'e')
    else:
        raise TypeError('Unsupported type')

def from_bencode(data):
    ret = []
    cur_idx = 0
    def read_one_datatype(cur_idx):
        # is string
        print(cur_idx)
        if data[cur_idx].isdigit():
            acc = ""
            while data[cur_idx].isdigit():
                acc += data[cur_idx]
                cur_idx += 1
            cur_idx += int(acc) + 1
            return (data[cur_idx - int(acc) : cur_idx], cur_idx)
        # is int
        if data[cur_idx] == 'i':
            cur_idx += 1
            acc = ""
            is_negative = False
            if data[cur_idx] == '-':
                cur_idx += 1
                is_negative = True
            while data[cur_idx].isdigit():
                acc += data[cur_idx]
                cur_idx += 1
            return (int(acc) * (-1 if is_negative else 1), cur_idx)

        # is list
        if data[cur_idx] == 'l':
            cur_idx += 1
            ret = []
            while data[cur_idx] != 'e':
                elm, cur_idx = read_one_datatype(cur_idx)
                ret.append(elm)
            cur_idx += 1
            return (ret, cur_idx)

        # is dict
        if data[cur_idx] == 'd':
            cur_idx += 1
            ret = {}
            while data[cur_idx] != 'e':
                key, cur_idx = read_one_datatype(cur_idx)
                val, cur_idx = read_one_datatype(cur_idx)
                ret[key] = val
            cur_idx += 1
            return (ret, cur_idx)
        raise ValueError('Invalid bencode')

    while cur_idx < len(data):
        val, cur_idx = read_one_datatype(cur_idx)
        ret.append(val)
    return ret

if __name__ == '__main__':
    print(to_bencode('spam'))
    print(to_bencode(3))
    print(to_bencode(['spam', 'eggs']))
    print(to_bencode({'cow': 'moo', 'spam': 'eggs'}))
    print(from_bencode('d3:cow3:moo4:spam4:eggse'))
